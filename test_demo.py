"""Tests for the preview demo entry point. Stdlib unittest, no network.
Run: python3 -m unittest test_demo -v
"""
import io
import unittest
from contextlib import redirect_stdout

import demo


def run_demo(argv):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = demo.main(argv)
    return code, buf.getvalue()


class DemoTests(unittest.TestCase):
    def test_normal_machine_recommends_and_labels(self):
        code, out = run_demo(["--ram-gb", "16", "--free-disk-gb", "50",
                              "--os", "linux", "--arch", "x86_64"])
        self.assertEqual(code, 0)
        self.assertIn("DEMO (shadow, not a live crew)", out)
        self.assertIn("Demo election: Hybrid", out)
        self.assertIn("greyed out] Fat", out)
        self.assertIn("Verified cache demo:", out)
        self.assertIn("Champion on this rubric:", out)
        self.assertIn("Nothing yet", out)
        self.assertIn("no trained child, no teacher, no live crew", out)
        self.assertIn("Demo code word: preview-evaluator-2026", out)

    def test_offline_greys_hybrid(self):
        code, out = run_demo(["--offline", "--ram-gb", "16",
                              "--free-disk-gb", "50", "--os", "linux",
                              "--arch", "x86_64"])
        self.assertEqual(code, 0)
        self.assertIn("Demo election: Thin", out)
        self.assertIn("greyed out] Hybrid", out)

    def test_greyed_choice_fails_closed_not_crash(self):
        code, out = run_demo(["--ram-gb", "16", "--free-disk-gb", "50",
                              "--os", "linux", "--arch", "x86_64",
                              "--choice", "fat"])
        self.assertEqual(code, 0)
        self.assertIn("No mode was elected", out)
        self.assertIn("fail-closed", out)

    def test_small_machine_no_election(self):
        code, out = run_demo(["--ram-gb", "4", "--free-disk-gb", "1",
                              "--os", "linux", "--arch", "x86_64"])
        self.assertEqual(code, 0)
        self.assertIn("No mode was elected", out)

    def test_cache_and_tournament_on_bundled_cards(self):
        cards = demo.load_sample_cards()
        self.assertGreaterEqual(len(cards), 1)
        hits, total = demo.cache_demo(cards)
        self.assertEqual(hits, total)
        scored = demo.tournament_demo(cards)
        self.assertEqual(len(scored), len(cards))
        self.assertGreaterEqual(scored[0][0], scored[-1][0])


if __name__ == "__main__":
    unittest.main()
