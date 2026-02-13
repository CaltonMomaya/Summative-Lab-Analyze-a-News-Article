import unittest
from src.text_analysis import (
    count_specific_word,
    identify_most_common_word,
    calculate_average_word_length,
    count_paragraphs,
    count_sentences,
)


class TestTextAnalysis(unittest.TestCase):

    def test_count_specific_word(self):
        self.assertEqual(count_specific_word("apple apple banana", "apple"), 2)
        self.assertEqual(count_specific_word("", "apple"), 0)

    def test_identify_most_common_word(self):
        self.assertEqual(identify_most_common_word("apple apple banana"), "apple")
        self.assertIsNone(identify_most_common_word(""))

    def test_average_word_length(self):
        self.assertAlmostEqual(
            calculate_average_word_length("apple banana"),
            (5 + 6) / 2
        )
        self.assertEqual(calculate_average_word_length(""), 0)

    def test_count_paragraphs(self):
        text = "Para1\n\nPara2"
        self.assertEqual(count_paragraphs(text), 2)
        self.assertEqual(count_paragraphs(""), 1)

    def test_count_sentences(self):
        text = "Hello world. How are you? Great!"
        self.assertEqual(count_sentences(text), 3)
        self.assertEqual(count_sentences(""), 1)


if __name__ == "__main__":
    unittest.main()
