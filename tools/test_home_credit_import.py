import tempfile
import unittest
import json
from pathlib import Path

import numpy as np
import pandas as pd

from import_home_credit_results import check_holdout_size, numeric, probabilities, stability_bins
from kaggle_home_credit_exports import export_stability_bins
from home_credit_v4_1 import contribution_bins


class ImportValidationTests(unittest.TestCase):
    def test_shap_histogram_merges_sparse_groups_and_preserves_counts(self):
        groups = contribution_bins(np.array([-.8] * 4 + [-.1] * 14 + [.3] * 10 + [.8] * 3))
        self.assertEqual(sum(row[2] for row in groups), 31)
        self.assertTrue(all(n >= 10 and a < b for a, b, n in groups))
        self.assertTrue(all(a[1] == b[0] for a, b in zip(groups, groups[1:])))

    def test_v41_aggregates_keep_independent_methods_and_model(self):
        asset = Path(__file__).resolve().parents[1] / "assets/projects/home-credit/results.json"
        manifest = json.loads(asset.read_text(encoding="utf-8"))
        v41 = manifest["v4_1"]
        self.assertEqual((v41["seed"], v41["folds"], v41["features"], v41["sampleSize"]), (42, 3, 125, 61503))
        self.assertEqual(manifest["v4"]["method"], "isotonic")
        raw, sigmoid, isotonic = v41["variants"]
        self.assertEqual([v["key"] for v in (raw, sigmoid, isotonic)], ["raw", "sigmoid", "isotonic"])
        self.assertTrue(all(len(v["curve"]) == 10 for v in v41["variants"]))
        self.assertTrue(all(raw[field] < v[field] for field in ("brier", "logLoss") for v in (sigmoid, isotonic)))
        self.assertEqual(len(v41["shap"]), 125)
        for feature in v41["shap"]:
            self.assertEqual(sum(row[2] for row in feature["bins"]), 300)
            self.assertTrue(all(n >= 10 for _, _, n in feature["bins"]))

    def test_received_bins_and_invalid_variants(self):
        source = Path(__file__).resolve().parents[1] / "assets/projects/home-credit/v5_stability_bins.csv"
        frame = pd.read_csv(source)
        psi = pd.DataFrame({"feature": [], "psi_diagnostico": []})
        report = {"dev_n": 246008, "holdout_n": 61503, "psi_score_diagnostico": 0}
        bins = stability_bins(source.parent, psi, report)
        self.assertEqual(len(bins), 7)
        self.assertEqual(bins["EXT_SOURCE_3"]["counts"][-1], [48805, 12160])
        self.assertTrue(all(item["exploratory"] for item in bins.values()))
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            for column, value, error in [
                ("lower", 80000, "discontinuous"),
                ("evaluation_count", 0, "Bin totals"),
                ("evaluation_pct", 0, "Published metrics"),
            ]:
                altered = frame.copy()
                altered.loc[1, column] = value
                altered.to_csv(directory / source.name, index=False)
                with self.subTest(column=column), self.assertRaisesRegex(ValueError, error):
                    stability_bins(directory, psi, report)

    def test_missing_or_invalid_probabilities_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "Missing columns: score"):
            probabilities(pd.DataFrame({"probability": [0.3]}), "score")
        for value in (np.nan, np.inf, -.1, 1.01):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "Invalid values"):
                probabilities(pd.DataFrame({"score": [value]}), "score")
        self.assertEqual(numeric(pd.DataFrame({"metric": [np.nan]}), ["metric"], allow_missing=True).shape, (1, 1))

    def test_run_mode_guards_against_mislabeled_holdouts(self):
        check_holdout_size(61503, "full")
        check_holdout_size(7000, "fast")
        with self.assertRaises(ValueError):
            check_holdout_size(7000, "full")

    def test_reference_bins_round_trip_and_psi_mismatch(self):
        reference = np.array([*range(11), np.nan])
        evaluation = np.array([*range(3, 14), np.inf])
        cuts = np.quantile(reference[:-1], np.linspace(0, 1, 11)[1:-1])
        edges = np.r_[-np.inf, cuts, np.inf]
        counts = np.array([
            [*np.histogram(reference[:-1], edges)[0], 1],
            [*np.histogram(evaluation[:-1], edges)[0], 1],
        ]) + 1e-6
        r, e = counts / counts.sum(axis=1, keepdims=True)
        expected = np.sum((e - r) * np.log(e / r))
        report = {"dev_n": 12, "holdout_n": 12, "psi_score_diagnostico": 0}
        psi = pd.DataFrame({"feature": ["AMT_CREDIT"], "psi_diagnostico": [expected]})
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            self.assertEqual(stability_bins(directory, psi, report), {})
            export_stability_bins(directory, {"AMT_CREDIT": (reference, evaluation)})
            result = stability_bins(directory, psi, report)["AMT_CREDIT"]
            self.assertEqual(result["counts"][-1], [1, 1])
            np.testing.assert_allclose(result["cuts"], cuts)
            with self.assertRaisesRegex(ValueError, "Published metrics"):
                stability_bins(directory, psi.assign(psi_diagnostico=0), report)


if __name__ == "__main__":
    unittest.main()
