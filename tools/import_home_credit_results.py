"""Build the public Home Credit manifest from private Kaggle CSV exports."""

import argparse
import json
from pathlib import Path
import zipfile

import numpy as np
import pandas as pd
from sklearn.calibration import calibration_curve
from sklearn.metrics import (
    average_precision_score, brier_score_loss, log_loss, precision_recall_curve,
    roc_auc_score, roc_curve,
)

from home_credit_v4_1 import import_v4_1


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


def required(frame, columns):
    missing = sorted(set(columns) - set(frame.columns))
    if missing:
        raise ValueError("Missing columns: " + ", ".join(missing))
    return frame.loc[:, columns]


def numeric(frame, columns, low=0, high=np.inf, allow_missing=False):
    values = required(frame, columns).to_numpy(dtype=float)
    valid = np.isfinite(values) & (values >= low) & (values <= high)
    if not np.all(valid | (np.isnan(values) if allow_missing else False)):
        raise ValueError(f"Invalid values in {', '.join(columns)}")
    return values


def labels(frame, column):
    values = required(frame, [column])[column]
    if set(values) != {0, 1}:
        raise ValueError(f"{column} must contain both binary classes and no missing labels")
    if "SK_ID_CURR" in frame and not frame["SK_ID_CURR"].is_unique:
        raise ValueError("Repeated application IDs in holdout export")
    return values.to_numpy(dtype=int)


def probabilities(frame, column):
    return numeric(frame, [column], high=1)[:, 0]


def points(x, y):
    # Keep endpoints while bounding the public payload. Score metrics use all rows.
    indices = np.linspace(0, len(x) - 1, min(500, len(x)), dtype=int)
    return np.column_stack((x[indices], y[indices])).round(6).tolist()


def baseline(directory, run, mode):
    frame = read(directory, "v1_cv_metrics.csv")
    numeric(frame, ["roc_auc", "average_precision"], high=1)
    if list(frame["fold"]) != list(range(1, len(frame) + 1)) or {"fast": 3, "full": 5}.get(mode, len(frame)) != len(frame) or len(frame) < 2:
        raise ValueError("Unexpected fold sequence or count for V1 mode")
    return {"run": run, "mode": mode, "folds": records(frame, ["fold", "roc_auc", "average_precision"])}


def features(directory, run, mode):
    frame = read(directory, "experimentos_v2.csv")
    numeric(frame, ["roc_auc_oof"], high=1)
    whole_counts(frame, ["n_features"], minimum=1)
    if len(frame) != 2 or set(frame["modelo"]) != {"application_baseline", "application_plus_history"}:
        raise ValueError("Expected the two V2 experiments on the common OOF protocol")
    return {"run": run, "mode": mode, "experiments": records(frame, ["modelo", "roc_auc_oof", "n_features"])}


def check_metrics(actual, published):
    if not np.allclose(actual, published, rtol=0, atol=1e-9):
        raise ValueError("Published metrics do not match the supplied predictions")


def check_holdout_size(size, mode):
    if mode == "full" and size != 61503 or mode == "fast" and size > 7000:
        raise ValueError("Holdout size does not match the declared competition run mode")


def comparison(directory, run, mode):
    frame = read(directory, "v3_holdout_predictions.csv")
    target = labels(frame, "TARGET_real")
    check_holdout_size(len(target), mode)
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
    selected = required(frame, columns)
    return selected.astype(object).where(pd.notna(selected), None).values.tolist()


def whole_counts(frame, columns, minimum=0):
    counts = numeric(frame, columns, low=minimum, high=2**53 - 1)
    if np.any(counts != np.floor(counts)):
        raise ValueError(f"Expected integer counts in {', '.join(columns)}")
    return counts.astype(np.int64)


def confusion_rows(frame):
    columns = ["threshold", "tp", "fp", "tn", "fn"]
    counts = whole_counts(frame, columns[1:])
    probabilities(frame, "threshold")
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


def calibration_metrics(target, score, key):
    observed, predicted = calibration_curve(target, score, n_bins=10, strategy="quantile")
    return {
        "key": key, "curve": points(predicted, observed),
        "rocAuc": roc_auc_score(target, score),
        "averagePrecision": average_precision_score(target, score),
        "brier": brier_score_loss(target, score),
        "logLoss": log_loss(target, np.clip(score, 1e-7, 1 - 1e-7)),
    }


def calibration(directory, run, mode):
    frame = read(directory, "v4_holdout_calibrated_predictions.csv")
    target = labels(frame, "target")
    check_holdout_size(len(target), mode)
    raw_score = probabilities(frame, "score_blend_raw")
    selected_score = probabilities(frame, "probability_blend_calibrated")
    variants = [calibration_metrics(target, raw_score, "raw"), calibration_metrics(target, selected_score, "calibrated")]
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
    alternatives = directory / "v4_holdout_calibration_variants.csv"
    if alternatives.is_file():
        if method is None:
            raise ValueError("V4 alternative calibration export requires the V4 metrics summary")
        alternate = read(directory, alternatives.name)
        if not np.array_equal(target, labels(alternate, "target")):
            raise ValueError("V4 alternative calibration labels must match the original holdout in order")
        check_metrics(raw_score, probabilities(alternate, "score_blend_raw"))
        check_metrics(selected_score, probabilities(alternate, f"probability_blend_{method}"))
        other = "sigmoid" if method == "isotonic" else "isotonic"
        variants.append(calibration_metrics(target, probabilities(alternate, f"probability_blend_{other}"), other))
    importance = read(directory, "v4_shap_feature_importance.csv")
    key = importance.columns[0]
    if key == "mean_abs_shap" or importance[key].isna().any() or not importance[key].is_unique:
        raise ValueError("SHAP export must include feature names")
    numeric(importance, ["mean_abs_shap"])
    return {
        "run": run, "mode": mode, "sampleSize": len(target), "variants": variants, "method": method,
        "decision": decision(directory, target, selected_score),
        "shap": records(importance.nlargest(20, "mean_abs_shap"), [key, "mean_abs_shap"]),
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
    sample_size = int(report["holdout_n"])
    reference_size = int(report["dev_n"])
    check_holdout_size(sample_size, mode)
    psi = read(directory, "v5_psi_features.csv")
    numeric(psi, ["psi_diagnostico"], allow_missing=True)
    if psi["feature"].isna().any() or not psi["feature"].is_unique:
        raise ValueError("V5 PSI requires distinct named features")
    segments = read(directory, "v5_segments.csv")
    whole_counts(segments, ["n"], minimum=1)
    if segments["n"].sum() > sample_size or not segments["segmento"].is_unique:
        raise ValueError("V5 segment sizes or labels are inconsistent")
    segment_metrics = ["prevalencia", "roc_auc", "average_precision", "brier", "flag_rate", "recall", "fpr"]
    numeric(segments, segment_metrics, high=1, allow_missing=True)
    intervals = read(directory, "v5_bootstrap_ci.csv")
    interval_cols = ["p2_5", "mediana_bootstrap", "p97_5"]
    if np.any(np.diff(numeric(intervals, interval_cols, high=1), axis=1) < 0):
        raise ValueError("V5 interval endpoints must be ordered")
    if min(sample_size, reference_size) <= 0 or not np.isfinite(report["psi_score_diagnostico"]) or report["psi_score_diagnostico"] < 0:
        raise ValueError("V5 sample sizes and score PSI must be valid")
    return {
        "run": run, "mode": mode, "sampleSize": sample_size,
        "referenceSize": reference_size, "segmentFeature": segment_feature,
        "scorePsi": report["psi_score_diagnostico"], "threshold": report["limiar_congelado_v4"],
        "quality": {
            "features": len(quality), "typeMismatches": int((~schema_ok).sum()),
            "missingAlerts": int(alerts.sum()),
            "topMissingChanges": records(top, ["feature", "missing_dev", "missing_hold", "delta_missing_pp"]),
        },
        "psi": records(psi, ["feature", "psi_diagnostico"]),
        "segments": records(segments, ["segmento", "n", *segment_metrics]),
        "intervals": records(intervals, ["metrica", *interval_cols]),
        "bins": stability_bins(directory, psi, report),
    }


def stability_bins(directory, psi, report):
    path = directory / "v5_stability_bins.csv"
    if not path.is_file():
        return {}
    frame = read(directory, path.name)
    count_columns = ["reference_count", "evaluation_count"]
    detailed = "bin" in frame or "lower" in frame
    if detailed:
        frame = required(frame, ["feature", "bin", "lower", "upper", *count_columns, "reference_pct", "evaluation_pct"])
    else:
        frame = required(frame, ["feature", "kind", "upper", *count_columns])
    published = dict(zip(psi["feature"], psi["psi_diagnostico"]))
    published["score"] = report["psi_score_diagnostico"]
    distributions = {}
    for name, group in frame.groupby("feature", sort=False, dropna=False):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("V5 stability bins require a feature name")
        bounds = group["upper"].to_numpy(dtype=float)
        cuts = bounds[:-2]
        if not 2 <= len(group) <= 11 or not np.all(np.isfinite(cuts)) or np.any(np.diff(cuts) <= 0):
            raise ValueError(f"Invalid V5 bin order or bounds for {name}")
        if detailed:
            lower = group["lower"].to_numpy(dtype=float)
            if (group["bin"].astype(str).tolist() != [*map(str, range(len(group) - 1)), "missing"]
                    or not np.isneginf(lower[0]) or not np.isposinf(bounds[-2])
                    or not np.array_equal(lower[1:-1], cuts)
                    or not np.isnan(lower[-1]) or not np.isnan(bounds[-1])):
                raise ValueError(f"Overlapping, discontinuous or invalid V5 bins for {name}")
        elif group["kind"].tolist() != ["numeric"] * (len(group) - 1) + ["missing"] or not np.all(np.isnan(bounds[-2:])):
            raise ValueError(f"Invalid V5 bin order or bounds for {name}")
        counts = whole_counts(group, count_columns)
        sizes = [report["dev_n"], report["holdout_n"]]
        if counts.sum(axis=0).tolist() != sizes:
            raise ValueError(f"Bin totals do not match V5 reference and holdout sizes for {name}")
        if detailed:
            percentages = numeric(group, ["reference_pct", "evaluation_pct"], high=1)
            check_metrics(counts / sizes, percentages)
        if name in published and np.isfinite(published[name]):
            # Original V5 rule: separate missing bin, 1e-6 pseudocount and renormalization.
            reference, evaluation = ((counts + 1e-6) / (counts + 1e-6).sum(axis=0)).T
            check_metrics(np.sum((evaluation - reference) * np.log(evaluation / reference)), published[name])
        distributions[name] = {"cuts": cuts.tolist(), "counts": counts.tolist()}
        if detailed:
            distributions[name]["exploratory"] = True
    return distributions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    loaders = (("v1", baseline), ("v2", features), ("v3", comparison), ("v4", calibration), ("v5", monitoring))
    for version, _ in loaders:
        parser.add_argument(f"--{version}", nargs=3, metavar=("EXPORT_DIR", "RUN_ID", "MODE"))
    parser.add_argument("--segment-feature", choices=["APP_AGE_YEARS", "AMT_CREDIT"])
    parser.add_argument("--v4-1", dest="v4_1", type=Path, metavar="ZIP")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if not args.v4_1 and not any(getattr(args, version) for version, _ in loaders):
        parser.error("provide at least one notebook export")
    if args.v5 and not args.segment_feature:
        parser.error("--v5 requires --segment-feature from the notebook log")

    manifest = {"schemaVersion": 1}
    if args.v4_1:
        try:
            manifest["v4_1"] = import_v4_1(args.v4_1, calibration_metrics, check_metrics)
        except (OSError, KeyError, TypeError, ValueError, zipfile.BadZipFile) as error:
            parser.error(f"v4.1 ({args.v4_1}): {error}")
    for version, loader in loaders:
        source = getattr(args, version)
        if source is None:
            continue
        directory, run, mode = source
        if mode not in {"full", "fast", "unknown"} or not run.strip():
            parser.error(f"{version}: provide a nonempty run ID and mode 'full', 'fast' or 'unknown'")
        extra = [args.segment_feature] if version == "v5" else []
        try:
            manifest[version] = loader(Path(directory), run, mode, *extra)
        except (FileNotFoundError, KeyError, TypeError, ValueError) as error:
            parser.error(f"{version} ({directory}): {error}")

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
