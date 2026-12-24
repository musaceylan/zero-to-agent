import unittest
from review import CASES, CORPUS, Passage, retrieve, review


class ReviewTests(unittest.TestCase):
    def test_decisions(self):
        for query, expected in CASES:
            with self.subTest(query=query):
                self.assertEqual(review(query, retrieve(query, 2)), expected)

    def test_ticket_alone_is_insufficient(self):
        query = CASES[0][0]
        self.assertIsNone(review(query, retrieve(query, 1)))

    def test_conflicting_versions(self):
        query = CASES[0][0]
        extra = Passage("R44", "Bluetooth 4.2 drops fixed in 4.4", "4.4")
        self.assertIsNone(review(query, retrieve(query, 6, CORPUS + (extra,))))

    def test_fix_is_not_an_affected_version(self):
        query = "Bluetooth drops 4.3"
        self.assertIsNone(review(query, retrieve(query, 5)))

    def test_invalid_limit(self):
        with self.assertRaises(ValueError):
            retrieve("anything", 0)


if __name__ == "__main__":
    unittest.main()
