import contextlib
import io
import unittest
from unittest.mock import patch

from quiz_game import QuizGame


class QuizGameInputTests(unittest.TestCase):
    def test_read_number_retries_empty_non_numeric_and_out_of_range_input(self):
        output = io.StringIO()

        with patch("builtins.input", side_effect=["", "abc", "5", "2"]):
            with contextlib.redirect_stdout(output):
                result = QuizGame.read_number("Choose: ", 1, 4)

        self.assertEqual(result, 2)
        self.assertIn("Input cannot be empty.", output.getvalue())
        self.assertIn("Invalid input.", output.getvalue())
        self.assertIn("Number must be between 1 and 4.", output.getvalue())


if __name__ == "__main__":
    unittest.main()
