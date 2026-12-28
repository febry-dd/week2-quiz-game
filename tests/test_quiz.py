import unittest

from quiz import Quiz


class QuizValidationTests(unittest.TestCase):
    def test_valid_quiz_accepts_four_distinct_choices(self):
        quiz = Quiz(
            "What is Python?",
            ["Language", "Editor", "Database", "Browser"],
            1,
        )

        self.assertTrue(quiz.is_valid())

    def test_question_and_choices_are_trimmed(self):
        quiz = Quiz(
            "  What is Python?  ",
            [" Language ", " Editor ", " Database ", " Browser "],
            1,
        )

        self.assertEqual(quiz.question, "What is Python?")
        self.assertEqual(quiz.choices[0], "Language")
        self.assertTrue(quiz.is_valid())

    def test_duplicate_choices_are_rejected_case_insensitively(self):
        quiz = Quiz(
            "What is Python?",
            ["Language", "language", "Database", "Browser"],
            1,
        )

        self.assertFalse(quiz.is_valid())

    def test_boolean_answer_is_rejected(self):
        quiz = Quiz(
            "What is Python?",
            ["Language", "Editor", "Database", "Browser"],
            True,
        )

        self.assertFalse(quiz.is_valid())

    def test_from_dict_supports_saved_quizzes_without_category(self):
        quiz = Quiz.from_dict(
            {
                "question": "What is Python?",
                "choices": ["Language", "Editor", "Database", "Browser"],
                "answer": 1,
            }
        )

        self.assertEqual(quiz.category, "General")
        self.assertTrue(quiz.is_valid())

    def test_serialization_round_trip_preserves_category(self):
        original = Quiz(
            "What is Python?",
            ["Language", "Editor", "Database", "Browser"],
            1,
            "Programming",
        )

        restored = Quiz.from_dict(original.to_dict())

        self.assertEqual(restored.to_dict(), original.to_dict())

    def test_from_dict_rejects_non_object_entry(self):
        with self.assertRaises(ValueError):
            Quiz.from_dict(["not", "an", "object"])


if __name__ == "__main__":
    unittest.main()
