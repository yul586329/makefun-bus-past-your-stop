import unittest

from main import ENTRY, validate


class TestEntry(unittest.TestCase):
    def test_final_sentence_length(self):
        self.assertLessEqual(len(ENTRY), 160)
        self.assertEqual(len(ENTRY), 157)

    def test_final_sentence_is_one_sentence(self):
        self.assertEqual(validate(ENTRY), ENTRY)
        self.assertTrue(ENTRY.endswith("."))

    def test_validate_rejects_multiple_sentences(self):
        with self.assertRaises(ValueError):
            validate("I drove past. You sat back down.")

    def test_validate_rejects_overlong(self):
        with self.assertRaises(ValueError):
            validate("x" * 161 + ".")

    def test_validate_rejects_whitespace_and_empty(self):
        with self.assertRaises(ValueError):
            validate(" padded sentence.")
        with self.assertRaises(ValueError):
            validate("")


if __name__ == "__main__":
    unittest.main()
