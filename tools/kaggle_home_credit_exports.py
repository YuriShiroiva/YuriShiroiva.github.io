"""Optional exports from the live V4/V5 notebook variables."""

from pathlib import Path

import numpy as np
import pandas as pd


def export_calibration_variants(output, calibrator, score_dev, y_dev, score_hold, y_hold):
    """Fit both calibrators on development scores and predict the same holdout."""
    frame = pd.DataFrame({"target": y_hold, "score_blend_raw": score_hold})
    for method in ("sigmoid", "isotonic"):
        frame[f"probability_blend_{method}"] = calibrator(method).fit(score_dev, y_dev).predict(score_hold)
    frame.to_csv(Path(output) / "v4_holdout_calibration_variants.csv", index=False)


def export_stability_bins(output, populations):
    """Use the V5 PSI cut rule, including its separate missing-value bin."""
    rows = []
    for name, (reference, evaluation) in populations.items():
        def finite(series):
            return pd.to_numeric(pd.Series(series), errors="coerce").replace([np.inf, -np.inf], np.nan)

        ref = finite(reference)
        eval_ = finite(evaluation)
        if ref.count() < 10 or eval_.empty:
            continue
        cuts = np.unique(np.quantile(ref.dropna().to_numpy(dtype=float), np.linspace(0, 1, 11)[1:-1]))
        edges = np.r_[-np.inf, cuts, np.inf]
        r = np.histogram(ref.dropna(), edges)[0]
        e = np.histogram(eval_.dropna(), edges)[0]
        for upper, reference_count, evaluation_count in zip([*cuts, None], r, e):
            rows.append((name, "numeric", upper, reference_count, evaluation_count))
        rows.append((name, "missing", None, ref.isna().sum(), eval_.isna().sum()))
    pd.DataFrame(rows, columns=["feature", "kind", "upper", "reference_count", "evaluation_count"]).to_csv(
        Path(output) / "v5_stability_bins.csv", index=False,
    )
