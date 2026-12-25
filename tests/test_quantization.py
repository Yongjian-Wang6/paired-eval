"""End-to-end checks for the synthetic weighting example."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

from paired_eval.core import align, load_csv

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / 'examples' / 'quantization.csv'


class QuantizationExampleTests(unittest.TestCase):
    def report(self, *flags):
        command = [sys.executable, '-m', 'paired_eval', str(CSV),
                   '--baseline', 'reference', '--candidate', 'quantized',
                   '--seed', '7', *flags]
        result = subprocess.run(command, cwd=ROOT, check=True, capture_output=True, text=True)
        return json.loads(result.stdout)

    def test_identical_questions_opposite_effects(self):
        micro = self.report()
        macro = self.report('--cluster')
        self.assertEqual(micro['input_sha256'], macro['input_sha256'])
        self.assertEqual(micro['n_independent_units'], 8)
        self.assertEqual(micro['baseline_mean'], 5 / 8)
        self.assertEqual(micro['candidate_mean'], 6 / 8)
        self.assertEqual(micro['improvement'], 1 / 8)
        self.assertEqual(macro['n_independent_units'], 2)
        self.assertEqual(macro['rows_per_independent_unit'], [6, 2])
        self.assertEqual(macro['baseline_mean'], 3 / 4)
        self.assertAlmostEqual(macro['candidate_mean'], 2 / 3)
        self.assertAlmostEqual(macro['improvement'], -1 / 12)
        self.assertTrue(macro['warnings'])

    def test_row_order_does_not_change_task_means(self):
        rows, _ = load_csv(CSV)
        left, right, sizes = align(rows[1::2] + rows[::2][::-1],
                                   'reference', 'quantized', cluster=True)
        self.assertEqual((left, right, sizes), ([0.5, 1.0], [5 / 6, 0.5], [6, 2]))

    def test_missing_generation_is_not_silently_skipped(self):
        rows, _ = load_csv(CSV)
        with self.assertRaisesRegex(ValueError, 'missing pairs'):
            align(rows[:-1], 'reference', 'quantized', cluster=True)
