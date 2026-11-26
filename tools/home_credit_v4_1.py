"""Read the private V4.1 ZIP and return only public aggregates."""

import json
import zipfile

import numpy as np
import pandas as pd


METHODS = {"raw": "score_raw", "sigmoid": "probability_sigmoid", "isotonic": "probability_isotonic"}
MIN_GROUP = 10
STEP = .05


def contribution_bins(values):
    """Round bin edges to a fixed grid and merge sparse adjacent bins."""
    codes, counts = np.unique(np.floor(values / STEP).astype(int), return_counts=True)
    start = int(codes[0])
    pending = 0
    groups = []
    for code, count in zip(codes, counts):
        pending += int(count)
        if pending >= MIN_GROUP:
            groups.append([start, int(code) + 1, pending])
            start = int(code) + 1
            pending = 0
    if not groups:
        raise ValueError("Not enough SHAP observations to aggregate")
    if pending:
        groups[-1][1] = int(codes[-1]) + 1
        groups[-1][2] += pending
    return [[round(a * STEP, 4), round(b * STEP, 4), n] for a, b, n in groups]


def import_v4_1(path, calibration_metrics, check_metrics):
    with zipfile.ZipFile(path) as archive:
        def csv(suffix, columns):
            name = f"v4_1_{suffix}.csv"
            if archive.getinfo(name).file_size > 16 * 1024 * 1024:
                raise ValueError(f"Oversized V4.1 export: {name}")
            with archive.open(name) as source:
                return pd.read_csv(source, usecols=columns, float_precision="round_trip", keep_default_na=False,
                                   na_values=[""])

        metadata = json.loads(archive.read("v4_1_shap_metadata.json"))
        expected = {
            "experiment": "Home Credit V4.1", "model": "LightGBM", "seed": 42,
            "folds": 3, "features": 125, "holdout_size": 61503, "development_size": 246008,
            "fast_mode": False, "shap_sample_size": 300,
            "calibration_model": "mean_of_cv_fold_models",
            "explanation_model": "separate_full_development_LightGBM",
        }
        if any(metadata.get(key) != value for key, value in expected.items()):
            raise ValueError("Unexpected V4.1 experiment metadata")
        holdout = csv("holdout_calibration_variants", ["target", *METHODS.values()])
        metric_columns = ["roc_auc", "average_precision", "brier", "logloss"]
        published = csv("calibration_metrics", ["method", *metric_columns]).set_index("method")
        curves = csv("calibration_curves", ["method", "bin", "mean_predicted", "fraction_positive"])
        importance = csv("shap_feature_importance", ["feature", "mean_abs_shap"]).set_index("feature")
        individual = csv("shap_individual", ["sample_row", "feature", "shap_value", "feature_value"])

    if len(holdout) != metadata["holdout_size"] or set(holdout["target"]) != {0, 1}:
        raise ValueError("Expected the full, binary-labeled V4.1 holdout")
    if not published.index.is_unique or set(published.index) != set(METHODS) or set(curves["method"]) != set(METHODS):
        raise ValueError("Expected one summary and a curve for each V4.1 method")
    variants = []
    for method, column in METHODS.items():
        score = holdout[column].to_numpy(dtype=float)
        if not np.all((score >= 0) & (score <= 1)):
            raise ValueError(f"Invalid holdout probabilities for {method}")
        actual = calibration_metrics(holdout["target"], score, method)
        check_metrics([actual[key] for key in ("rocAuc", "averagePrecision", "brier", "logLoss")],
                      published.loc[method, metric_columns].to_numpy(dtype=float))
        curve = curves.loc[curves["method"].eq(method)].sort_values("bin")
        curve_points = curve[["mean_predicted", "fraction_positive"]].to_numpy(dtype=float)
        if (curve["bin"].tolist() != list(range(len(actual["curve"])))
                or not np.all((curve_points >= 0) & (curve_points <= 1))
                or not np.allclose(actual["curve"], curve_points, atol=5.01e-7, rtol=0)):
            raise ValueError(f"Published V4.1 calibration curve differs from quantile recomputation: {method}")
        actual["curve"] = curve_points.round(6).tolist()
        variants.append(actual)

    groups = individual.groupby("feature", sort=False)
    sample_size, feature_count = metadata["shap_sample_size"], metadata["features"]
    if (len(individual) != sample_size * feature_count or individual.duplicated(["sample_row", "feature"]).any()
            or individual["sample_row"].isna().any() or individual["feature"].isna().any()
            or individual["sample_row"].nunique() != sample_size or len(groups) != feature_count
            or not importance.index.is_unique or set(groups.groups) != set(importance.index)
            or not np.isfinite(individual["shap_value"].to_numpy(dtype=float)).all()):
        raise ValueError("Incomplete or invalid V4.1 SHAP sample")
    shap = []
    for name, rows in groups:
        values = rows["shap_value"].to_numpy(dtype=float)
        if len(values) != sample_size:
            raise ValueError(f"Unexpected number of SHAP records for {name}")
        mean = float(np.abs(values).mean())
        check_metrics(mean, importance.loc[name, "mean_abs_shap"])
        missing = int(rows["feature_value"].isna().sum())
        shap.append({
            "feature": name, "meanAbs": round(mean, 8), "bins": contribution_bins(values),
            "missing": missing if missing == 0 or missing >= MIN_GROUP else None,
        })
    shap.sort(key=lambda feature: -feature["meanAbs"])
    return {
        "seed": metadata["seed"], "folds": metadata["folds"], "features": feature_count,
        "sampleSize": metadata["holdout_size"], "shapSampleSize": sample_size,
        "shapScale": "model_output_unverified", "variants": variants, "shap": shap,
    }
