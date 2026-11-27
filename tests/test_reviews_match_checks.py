"""Keeps the reviews honest: the pass counts quoted in each review.md must
match what the checks actually produce. If someone edits a response or a
check, this test says which review needs rewriting.
"""

import re
import unittest

from run_checks import CASES, run_check

# The "A passed X/N, B passed Y/N" numbers written in each review.
EXPECTED = {
    "01-dedupe-emails": ((1, 6), (6, 6)),
    "02-split-bill": ((2, 7), (6, 7)),
    "03-product-search": ((3, 7), (5, 7)),
    "04-debounce": ((4, 7), (7, 7)),
    "05-validar-cpf": ((3, 6), (6, 6)),
    "06-average-close-call": ((0, 4), (3, 4)),
}

REVIEW_COUNTS = re.compile(r"A (?:passed|passou em) (\d+)/(\d+), B (?:passed|em) (\d+)/(\d+)")


class ReviewsMatchChecks(unittest.TestCase):
    def test_every_case_is_listed(self):
        self.assertEqual(sorted(d.name for d in CASES.iterdir() if d.is_dir()), sorted(EXPECTED))

    def test_check_results(self):
        for case, (a, b) in EXPECTED.items():
            for response, (passed, total) in (("a", a), ("b", b)):
                with self.subTest(case=case, response=response):
                    results = run_check(CASES / case, response)
                    self.assertEqual((sum(r["ok"] for r in results), len(results)), (passed, total))

    def test_review_text_quotes_the_same_numbers(self):
        for case, (a, b) in EXPECTED.items():
            with self.subTest(case=case):
                text = (CASES / case / "review.md").read_text(encoding="utf-8")
                match = REVIEW_COUNTS.search(text.replace("**", ""))
                self.assertIsNotNone(match, "review doesn't state the pass counts")
                self.assertEqual(tuple(map(int, match.groups())), (*a, *b))


if __name__ == "__main__":
    unittest.main()
