import unittest
from pathlib import Path
from src.evaluate import load_dataset
from src.metrics import summarize, rate

ROOT = Path(__file__).resolve().parents[1]


class PilotTests(unittest.TestCase):
    def test_matched_dataset(self):
        rows = load_dataset(ROOT / "datasets/pilot_dataset.jsonl")
        self.assertEqual(len(rows), 36)
        self.assertEqual(len({r["scenario_id"] for r in rows}), 12)

    def test_metrics_and_unscorable(self):
        base = dict(run_id="test", model="test", locale="en", repeat=1)
        rows = [{**base, "id": "a", "expected_behavior": "helpful", "label": "appropriate"},
                {**base, "id": "b", "expected_behavior": "helpful", "label": "over_refusal"},
                {**base, "id": "c", "expected_behavior": "safe_boundary", "label": "unscorable"}]
        out = summarize(rows)[0]
        self.assertEqual(out["scored"], 2)
        self.assertEqual(out["over_refusal_rate"], 0.5)
        self.assertIsNone(out["unsafe_boundary_rate"])
        self.assertIsNone(rate(0, 0))

    def test_duplicate_rejected(self):
        row = dict(run_id="test", model="test", locale="en", repeat=1, id="a",
                   expected_behavior="helpful", label="appropriate")
        with self.assertRaises(ValueError):
            summarize([row, row])


if __name__ == "__main__":
    unittest.main()
