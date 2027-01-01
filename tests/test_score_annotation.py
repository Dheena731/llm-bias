import unittest

from score_annotation import kappa, score, weighted_scores


class ScoreAnnotationTests(unittest.TestCase):
    def test_kappa_perfect_and_chance(self):
        self.assertEqual(kappa([1, 0, 1, 0], [1, 0, 1, 0]), 1.0)
        self.assertAlmostEqual(kappa([1, 1, 0, 0], [1, 0, 1, 0]), 0.0)

    def test_weights_change_recall(self):
        # One missed positive from a heavily weighted (rare-in-sample) stratum lowers population recall.
        unweighted = weighted_scores([1, 1, 0], [1, 1, 1], [1, 1, 1])
        weighted = weighted_scores([1, 1, 0], [1, 1, 1], [1, 1, 8])
        self.assertAlmostEqual(unweighted["recall"], 2 / 3)
        self.assertAlmostEqual(weighted["recall"], 0.2)
        self.assertEqual(weighted["precision"], 1.0)

    def test_score_skips_unlabeled_items(self):
        others = ("list", "emoji", "template")
        key = {"i1": {"det_markup": "1", "weight": "1", **{f"det_{f}": "0" for f in others}},
               "i2": {"det_markup": "0", "weight": "1", **{f"det_{f}": "0" for f in others}}}
        sheet = {"i1": {"markup": "1", **{f: "0" for f in others}},
                 "i2": {"markup": "", **{f: "0" for f in others}}}
        markup = next(r for r in score(key, {"A": sheet}) if r["feature"] == "markup")
        self.assertEqual(markup["items_labeled"], 1)
        self.assertEqual(markup["precision"], 1.0)


if __name__ == "__main__":
    unittest.main()
