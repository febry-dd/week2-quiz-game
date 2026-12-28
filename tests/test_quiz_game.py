import contextlib
import json
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from quiz_game import QuizGame


class QuizGameStateLoadingTests(unittest.TestCase):
    def test_load_state_supports_legacy_quiz_without_category(self):
        state = {
            "quizzes": [
                {
                    "question": "What is Python?",
                    "choices": ["Language", "Editor", "Database", "Browser"],
                    "answer": 1,
                }
            ],
            "best_score": 1,
        }

        with tempfile.TemporaryDirectory() as directory:
            state_file = Path(directory) / "state.json"
            state_file.write_text(json.dumps(state), encoding="utf-8")

            with patch.object(QuizGame, "STATE_FILE", state_file):
                with contextlib.redirect_stdout(io.StringIO()):
                    game = QuizGame()

        self.assertEqual(len(game.quizzes), 1)
        self.assertEqual(game.quizzes[0].category, "General")
        self.assertEqual(game.best_score, 1)

    def test_invalid_state_is_replaced_with_default_quizzes(self):
        with tempfile.TemporaryDirectory() as directory:
            state_file = Path(directory) / "state.json"
            state_file.write_text("[]", encoding="utf-8")

            with patch.object(QuizGame, "STATE_FILE", state_file):
                with contextlib.redirect_stdout(io.StringIO()):
                    game = QuizGame()

            saved_state = json.loads(state_file.read_text(encoding="utf-8"))

        self.assertEqual(len(game.quizzes), 6)
        self.assertIsNone(game.best_score)
        self.assertEqual(len(saved_state["quizzes"]), 6)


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
