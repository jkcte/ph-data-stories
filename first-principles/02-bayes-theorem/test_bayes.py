import unittest
from fractions import Fraction

from bayes import COMMON, MESSAGES, RARE, RARE_FLAGGED_WITH_LINK, bayes, scam_share


class BayesTests(unittest.TestCase):
    def test_exact_scene_ids(self):
        self.assertEqual(MESSAGES, set(range(1, 1001)))
        self.assertEqual(RARE.scams, set(range(1, 21)))
        self.assertEqual(COMMON.scams, set(range(1, 201)))
        self.assertEqual(RARE.flags & RARE.scams, set(range(1, 19)))
        self.assertEqual(RARE.flags & RARE.normal, set(range(201, 250)))
        self.assertEqual(COMMON.flags & COMMON.scams, set(range(1, 19)) | set(range(21, 183)))
        self.assertEqual(COMMON.flags & COMMON.normal, set(range(201, 241)))
        self.assertEqual(RARE_FLAGGED_WITH_LINK & RARE.scams, set(range(1, 13)))
        self.assertEqual(RARE_FLAGGED_WITH_LINK & RARE.normal, set(range(201, 208)))

    def test_preserved_rates_and_persistent_dots(self):
        for inbox in (RARE, COMMON):
            self.assertEqual(inbox.scams | inbox.normal, MESSAGES)
            self.assertEqual(Fraction(len(inbox.flags & inbox.scams), len(inbox.scams)), Fraction(9, 10))
            self.assertEqual(Fraction(len(inbox.flags & inbox.normal), len(inbox.normal)), Fraction(1, 20))
        self.assertEqual(COMMON.scams - RARE.scams, set(range(21, 201)))
        self.assertLessEqual(RARE_FLAGGED_WITH_LINK, RARE.flags)

    def test_counts_and_bayes_formula_agree(self):
        rare = scam_share(RARE, RARE.flags)
        common = scam_share(COMMON, COMMON.flags)
        link = scam_share(RARE, RARE_FLAGGED_WITH_LINK)
        self.assertEqual(rare, (18, 67, Fraction(18, 67)))
        self.assertEqual(common, (180, 220, Fraction(9, 11)))
        self.assertEqual(link, (12, 19, Fraction(12, 19)))
        self.assertEqual(rare[2], bayes(Fraction(1, 50), Fraction(9, 10), Fraction(1, 20)))
        self.assertEqual(common[2], bayes(Fraction(1, 5), Fraction(9, 10), Fraction(1, 20)))
        self.assertEqual(link[2], bayes(rare[2], Fraction(2, 3), Fraction(1, 7)))

    def test_conditional_edge_cases(self):
        self.assertEqual(bayes(0, 1, 1), 0)
        self.assertEqual(bayes(1, 1, 0), 1)
        for probabilities in ((0, 1, 0), (Fraction(1, 2), 0, 0), (2, 1, 1)):
            with self.assertRaises(ValueError):
                bayes(*probabilities)
        for ids in ([], [1001]):
            with self.assertRaises(ValueError):
                scam_share(RARE, ids)


if __name__ == "__main__":
    unittest.main()
