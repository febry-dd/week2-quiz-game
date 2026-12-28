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


class QuizGameQuizCreationTests(unittest.TestCase):
    def test_add_quiz_persists_valid_quiz(self):
        with tempfile.TemporaryDirectory() as directory:
            state_file = Path(directory) / "state.json"
            with patch.object(QuizGame, "STATE_FILE", state_file):
                with contextlib.redirect_stdout(io.StringIO()):
                    game = QuizGame()
                    with patch(
                        "builtins.input",
                        side_effect=[
                            "What is Python?",
                            "Programming",
                            "Language",
                            "Editor",
                            "Database",
                            "Browser",
                            "1",
                        ],
                    ):
                        game.add_quiz()

            saved_state = json.loads(state_file.read_text(encoding="utf-8"))

        self.assertEqual(len(game.quizzes), 7)
        self.assertEqual(game.quizzes[-1].question, "What is Python?")
        self.assertEqual(saved_state["quizzes"][-1]["category"], "Programming")

    def test_add_quiz_rolls_back_when_save_fails(self):
        game = QuizGame.__new__(QuizGame)
        game.quizzes = QuizGame.default_quizzes()
        original_count = len(game.quizzes)
        inputs = [
            "What is Python?",
            "Programming",
            "Language",
            "Editor",
            "Database",
            "Browser",
            "1",
        ]

        with patch.object(game, "save_state", return_value=False):
            with patch("builtins.input", side_effect=inputs):
                with contextlib.redirect_stdout(io.StringIO()):
                    game.add_quiz()

        self.assertEqual(len(game.quizzes), original_count)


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
