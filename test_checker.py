import unittest

from checker import classify_claim, check_answer


class TestClaimChecker(unittest.TestCase):
    def setUp(self):
        self.reference = (
            "Python was created by Guido van Rossum. "
            "Python was first released in 1991."
        )

    def test_supported_claim(self):
        verdict = classify_claim(
            "Python was created by Guido van Rossum.",
            self.reference,
        )
        self.assertEqual(verdict, "Supported")

    def test_not_supported_claim(self):
        verdict = classify_claim(
            "The moon is made of cheese.",
            self.reference,
        )
        self.assertEqual(verdict, "Not Supported")

    def test_in_between_claim(self):
        verdict = classify_claim(
            "Python was released in 1995.",
            self.reference,
        )
        self.assertEqual(verdict, "In Between")

    def test_multiple_claims(self):
        results = check_answer(
            self.reference,
            "Python was created by Guido van Rossum. "
            "The moon is made of cheese.",
        )
        self.assertEqual(len(results), 2)


if __name__ == "__main__":
    unittest.main()
