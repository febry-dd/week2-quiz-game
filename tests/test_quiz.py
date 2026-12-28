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


if __name__ == "__main__":
    unittest.main()
