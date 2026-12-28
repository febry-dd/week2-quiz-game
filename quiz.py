"""Quiz model: stores one question, its category, and validates its answer."""


class Quiz:
    def __init__(
        self,
        question: str,
        choices: list[str],
        answer: int,
        category: str = "General",
    ):
        self.question = question.strip() if isinstance(question, str) else ""

        self.choices = (
            [choice.strip() for choice in choices]
            if isinstance(choices, list)
            and all(isinstance(choice, str) for choice in choices)
            else []
        )

        self.answer = answer
        self.category = (
            category.strip()
            if isinstance(category, str) and category.strip()
            else "General"
        )

    def is_valid(self) -> bool:
        if len(self.question) < 5:
            return False

        if len(self.choices) != 4:
            return False

        if not all(choice for choice in self.choices):
            return False

        normalized_choices = [choice.casefold() for choice in self.choices]

        if len(set(normalized_choices)) != 4:
            return False

        if not isinstance(self.answer, int) or isinstance(self.answer, bool):
            return False

        if not 1 <= self.answer <= 4:
            return False

        if not self.category or len(self.category) > 50:
            return False

        return True

    def show(self, number: int) -> None:
        print(f"\nQuestion {number}: [{self.category}]")
        print(self.question)

        for index, choice in enumerate(self.choices, start=1):
            print(f"  {index}. {choice}")

    def check_answer(self, user_answer: int) -> bool:
        return user_answer == self.answer

    def to_dict(self) -> dict:
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
            "category": self.category,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Quiz":
        if not isinstance(data, dict):
            raise ValueError("Quiz entry must be an object.")

        quiz = cls(
            question=data.get("question", ""),
            choices=data.get("choices", []),
            answer=data.get("answer", 0),
            category=data.get("category", "General"),
        )

        if not quiz.is_valid():
            raise ValueError("Quiz entry has invalid fields.")

        return quiz