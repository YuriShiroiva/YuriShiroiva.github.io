"""Build the public Home Credit manifest from private Kaggle CSV exports."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.calibration import calibration_curve
from sklearn.metrics import (
    average_precision_score, brier_score_loss, log_loss, precision_recall_curve,
    roc_auc_score, roc_curve,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/projects/home-credit/results.json"
MODELS = {
    "LightGBM": "LightGBM",
    "XGBoost": "XGBoost",
    "CatBoost": "CatBoost",
    "Blending": "Blend igualitário",
    "Stacking": "Stacking logístico",
}


def read(directory, name):
    return pd.read_csv(directory / name, float_precision="round_trip")


def labels(frame, column):
    values = frame[column]
    if set(values) != {0, 1}:
        raise ValueError(f"{column} must contain both binary classes and no missing labels")
    if "SK_ID_CURR" in frame and not frame["SK_ID_CURR"].is_unique:
        raise ValueError("Repeated application IDs in holdout export")
    return values.to_numpy(dtype=int)


def probabilities(frame, column):
    values = frame[column].to_numpy(dtype=float)
    if not np.all((values >= 0) & (values <= 1)):
        raise ValueError(f"{column} contains missing or invalid probabilities")
    return values


def points(x, y):
    # Keep endpoints while bounding the public payload. Score metrics use all rows.
    indices = np.linspace(0, len(x) - 1, min(500, len(x)), dtype=int)
    return np.column_stack((x[indices], y[indices])).round(6).tolist()


def baseline(directory, run, mode):
    frame = read(directory, "v1_cv_metrics.csv")
    return {"run": run, "mode": mode, "folds": records(frame, ["fold", "roc_auc", "average_precision"])}


def features(directory, run, mode):
    frame = read(directory, "experimentos_v2.csv")
    return {"run": run, "mode": mode, "experiments": records(frame, ["modelo", "roc_auc_oof", "n_features"])}


def check_metrics(actual, published):
    if not np.allclose(actual, published, rtol=0, atol=1e-9):
        raise ValueError("Published metrics do not match the supplied predictions")


def comparison(directory, run, mode):
    frame = read(directory, "v3_holdout_predictions.csv")
    target = labels(frame, "TARGET_real")
    models = []
    for name, column in MODELS.items():
        score = probabilities(frame, column)
        fpr, tpr, _ = roc_curve(target, score)
        precision, recall, _ = precision_recall_curve(target, score)
        models.append({
            "name": name, "rocAuc": roc_auc_score(target, score),
            "averagePrecision": average_precision_score(target, score),
            "brier": brier_score_loss(target, score),
            "roc": points(fpr, tpr), "pr": points(recall[::-1], precision[::-1]),
        })
    summary = directory / "v3_model_comparison.csv"
    if summary.is_file():
        published = read(directory, summary.name).set_index("modelo").loc[list(MODELS.values())]
        check_metrics([[model["rocAuc"], model["averagePrecision"]] for model in models],
                      published[["roc_auc_holdout", "average_precision_holdout"]].to_numpy())
    return {"run": run, "mode": mode, "sampleSize": len(target),
            "prevalence": float(target.mean()), "models": models}


def records(frame, columns):
    return frame.loc[:, columns].astype(object).where(pd.notna(frame.loc[:, columns]), None).values.tolist()


def confusion_rows(frame):
    columns = ["threshold", "tp", "fp", "tn", "fn"]
    counts = frame[columns[1:]].to_numpy(dtype=float)
    if not np.all(np.isfinite(counts) & (counts >= 0) & (counts == counts.astype(int))):
        raise ValueError("Confusion counts must be nonnegative integers")
    return [[float(threshold), *map(int, row)] for threshold, row in zip(frame["threshold"], counts)]


def score_histograms(dev, target, score):
    """Build aligned [lower, upper) bins, including score 1 in the last bin."""
    cutoffs = np.array([row[0] for row in dev])
    edges = np.concatenate(([0.0], cutoffs, [1.0]))
    positives = dev[0][1] + dev[0][4]
    negatives = dev[0][2] + dev[0][3]
    development = [
        (-np.diff([count, *(row[index] for row in dev), 0])).tolist()
        for count, index in ((positives, 1), (negatives, 2))
    ]
    if np.any(np.asarray(development) < 0):
        raise ValueError("Flagged counts must be nonincreasing by threshold")
    evaluation = [np.histogram(score[target == label], bins=edges)[0].tolist() for label in (1, 0)]
    return {"edges": np.round(edges, 4).tolist(), "development": development, "holdout": evaluation}


def decision(directory, target, calibrated):
    dev = confusion_rows(read(directory, "v4_threshold_development.csv"))
    holdout = confusion_rows(read(directory, "v4_threshold_holdout.csv"))
    fixed = min(dev, key=lambda row: row[2] + 10 * row[4]) if dev else None
    if len(dev) != 99 or not np.allclose([row[0] for row in dev], np.arange(1, 100) / 100):
        raise ValueError("V4 development export must cover the 1%–99% threshold grid")
    if len({(row[1] + row[4], row[2] + row[3]) for row in dev}) != 1 or min(
        dev[0][1] + dev[0][4], dev[0][2] + dev[0][3]
    ) <= 0:
        raise ValueError("V4 development class totals must be positive and fixed across thresholds")
    if len(holdout) != 1 or not np.isclose(fixed[0], holdout[0][0]):
        raise ValueError("V4 holdout threshold must match the frozen development optimum (costs 1 and 10)")
    threshold, *published = holdout[0]
    flagged = calibrated >= threshold
    positive = target == 1
    observed = [int(mask.sum()) for mask in (
        flagged & positive, flagged & ~positive, ~flagged & ~positive, ~flagged & positive,
    )]
    if published != observed:
        raise ValueError("V4 holdout counts do not match the supplied calibrated predictions")
    return {"development": dev, "holdout": holdout[0],
            "scoreBins": score_histograms(dev, target, calibrated)}


def calibration(directory, run, mode):
    frame = read(directory, "v4_holdout_calibrated_predictions.csv")
    target = labels(frame, "target")
    variants = []
    for key, column in (("raw", "score_blend_raw"), ("calibrated", "probability_blend_calibrated")):
        score = probabilities(frame, column)
        observed, predicted = calibration_curve(target, score, n_bins=10, strategy="quantile")
        variants.append({
            "key": key, "curve": points(predicted, observed),
            "rocAuc": roc_auc_score(target, score),
            "averagePrecision": average_precision_score(target, score),
            "brier": brier_score_loss(target, score),
            "logLoss": log_loss(target, np.clip(score, 1e-7, 1 - 1e-7)),
        })
    summary = directory / "v4_calibration_holdout_metrics.csv"
    method = None
    if summary.is_file():
        published = read(directory, summary.name)
        raw = published.loc[published["modelo"].eq("Blend bruto")]
        calibrated = published.loc[published["modelo"].str.fullmatch(r"Blend calibrado \((sigmoid|isotonic)\)")]
        if len(raw) != 1 or len(calibrated) != 1:
            raise ValueError("Expected one raw blend and one calibrated blend in the V4 summary")
        method = calibrated["modelo"].iloc[0].split("(")[-1][:-1]
        check_metrics(
            [[v["rocAuc"], v["averagePrecision"], v["brier"], v["logLoss"]] for v in variants],
            pd.concat([raw, calibrated])[["roc_auc", "average_precision", "brier", "logloss"]].to_numpy(),
        )
    importance = read(directory, "v4_shap_feature_importance.csv")
    if importance.columns[0] == "mean_abs_shap":
        raise ValueError("SHAP export must include feature names")
    return {
        "run": run, "mode": mode, "sampleSize": len(target), "variants": variants, "method": method,
        "decision": decision(directory, target, score),
        "shap": records(importance.head(20), [importance.columns[0], "mean_abs_shap"]),
    }


def monitoring(directory, run, mode, segment_feature):
    report = json.loads((directory / "v5_model_monitoring_report.json").read_text(encoding="utf-8"))
    quality = read(directory, "v5_data_quality.csv")
    delta = (quality["missing_hold"] - quality["missing_dev"]) * 100
    check_metrics(delta, quality["delta_missing_pp"])
    schema_ok = quality["dtype_dev"].eq(quality["dtype_hold"])
    alerts = delta.abs().ge(5)
    if not schema_ok.equals(quality["schema_ok"]) or not alerts.equals(quality["alert_missing_5pp"]):
        raise ValueError("V5 data quality flags do not match the exported types or missing rates")
    if bool(schema_ok.all()) != report["esquema_compativel"] or int(alerts.sum()) != report["quantidade_alertas_missing_5pp"]:
        raise ValueError("V5 monitoring report does not match its data quality export")
    top = quality.loc[delta.abs().nlargest(5).index]
    return {
        "run": run, "mode": mode, "sampleSize": int(report["holdout_n"]),
        "referenceSize": int(report["dev_n"]), "segmentFeature": segment_feature,
        "scorePsi": report["psi_score_diagnostico"], "threshold": report["limiar_congelado_v4"],
        "quality": {
            "features": len(quality), "typeMismatches": int((~schema_ok).sum()),
            "missingAlerts": int(alerts.sum()),
            "topMissingChanges": records(top, ["feature", "missing_dev", "missing_hold", "delta_missing_pp"]),
        },
        "psi": records(read(directory, "v5_psi_features.csv"), ["feature", "psi_diagnostico"]),
        "segments": records(read(directory, "v5_segments.csv"), [
            "segmento", "n", "prevalencia", "roc_auc", "average_precision", "brier", "flag_rate", "recall", "fpr",
        ]),
        "intervals": records(read(directory, "v5_bootstrap_ci.csv"), [
            "metrica", "p2_5", "mediana_bootstrap", "p97_5",
        ]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    loaders = (("v1", baseline), ("v2", features), ("v3", comparison), ("v4", calibration), ("v5", monitoring))
    for version, _ in loaders:
        parser.add_argument(f"--{version}", nargs=3, metavar=("EXPORT_DIR", "RUN_ID", "MODE"))
    parser.add_argument("--segment-feature", choices=["APP_AGE_YEARS", "AMT_CREDIT"])
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if not any(getattr(args, version) for version, _ in loaders):
        parser.error("provide at least one notebook export")
    if args.v5 and not args.segment_feature:
        parser.error("--v5 requires --segment-feature from the notebook log")

    manifest = {"schemaVersion": 1}
    for version, loader in loaders:
        source = getattr(args, version)
        if source is None:
            continue
        directory, run, mode = source
        if mode not in {"full", "fast", "unknown"} or not run.strip():
            parser.error(f"{version}: provide a nonempty run ID and mode 'full', 'fast' or 'unknown'")
        extra = [args.segment_feature] if version == "v5" else []
        manifest[version] = loader(Path(directory), run, mode, *extra)

    chart_files = {
        "v4": ["shap_summary.png", "shap_waterfall.png"],
        "v5": ["population_distributions.png"],
    }
    for version, names in chart_files.items():
        if version in manifest:
            manifest[version]["charts"] = [
                name for name in names if (args.output.parent / "charts" / name).is_file()
            ]
    payload = json.dumps(manifest, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    temp = args.output.with_suffix(".tmp")
    temp.write_text(payload + "\n", encoding="utf-8")
    temp.replace(args.output)


if __name__ == "__main__":
    main()
