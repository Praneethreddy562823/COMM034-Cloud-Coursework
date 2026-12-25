
import unittest
import tempfile
from pathlib import Path

from src.text_analysis import (
    word_frequency,
    sentence_start_words,
    sentence_length_statistics
)


class TestA1Validation(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_file = Path(self.temp_dir.name) / "test_input.txt"

    def tearDown(self):
        self.temp_dir.cleanup()

    def create_file(self, content):
        self.test_file.write_text(content, encoding="utf-8")
        return str(self.test_file)

    def test_word_frequency(self):
        filename = self.create_file(
            "Python python DATA data the and programming."
        )

        result = word_frequency(filename)

        self.assertEqual(
            result,
            [("python", 2), ("data", 2), ("programming", 1)]
        )

    def test_word_frequency_excludes_stop_words(self):
        filename = self.create_file(
            "the and is are Python useful"
        )

        result = word_frequency(filename)

        self.assertEqual(result, [("python", 1), ("useful", 1)])

    def test_word_frequency_returns_maximum_50_words(self):
        words = [
            f"word{chr(97 + i // 26)}{chr(97 + i % 26)}"
            for i in range(55)
        ]

        filename = self.create_file(" ".join(words))
        result = word_frequency(filename)

        self.assertEqual(len(result), 50)

    def test_sentence_start_words(self):
        filename = self.create_file(
            "Python is useful. Python works! Data helps?"
        )

        result = sentence_start_words(filename)

        self.assertEqual(result[0], ("python", 2))
        self.assertIn(("data", 1), result)

    def test_sentence_start_words_returns_maximum_30(self):
        sentences = [
            f"Word{chr(97 + i // 26)}{chr(97 + i % 26)} is useful."
            for i in range(35)
        ]

        filename = self.create_file(" ".join(sentences))
        result = sentence_start_words(filename)

        self.assertEqual(len(result), 30)

    def test_sentence_length_statistics(self):
        filename = self.create_file(
            "Python works. Data science is useful! "
            "Cloud computing is powerful?"
        )

        result = sentence_length_statistics(filename)

        self.assertAlmostEqual(result["mean"], 10 / 3)
        self.assertEqual(result["median"], 4)

        self.assertAlmostEqual(
            result["standard_deviation"],
            0.94280904,
            places=6
        )

    def test_empty_file(self):
        filename = self.create_file("")

        self.assertEqual(word_frequency(filename), [])
        self.assertEqual(sentence_start_words(filename), [])

        result = sentence_length_statistics(filename)

        self.assertIsNone(result["mean"])
        self.assertIsNone(result["median"])
        self.assertIsNone(result["standard_deviation"])


if __name__ == "__main__":
    unittest.main()
