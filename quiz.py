"""Quiz model: stores one question and validates its answer."""


class Quiz:
    def __init__(self, question: str, choices: list[str], answer: int):
        self.question = question.strip()
        self.choices = [choice.strip() for choice in choices]
        self.answer = answer

    def is_valid(self) -> bool:
        return (
            bool(self.question)
            and len(self.choices) == 4
            and all(bool(choice) for choice in self.choices)
            and isinstance(self.answer, int)
            and not isinstance(self.answer, bool)
            and 1 <= self.answer <= 4
        )

    def show(self, number: int) -> None:
        print(f"\nQuestion {number}: {self.question}")
        for index, choice in enumerate(self.choices, start=1):
            print(f"  {index}. {choice}")

    def check_answer(self, user_answer: int) -> bool:
        return user_answer == self.answer

    def to_dict(self) -> dict:
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Quiz":
        if not isinstance(data, dict):
            raise ValueError("Quiz entry must be an object.")
        quiz = cls(
            question=data.get("question", ""),
            choices=data.get("choices", []),
            answer=data.get("answer", 0),
        )
        if not quiz.is_valid():
            raise ValueError("Quiz entry has invalid fields.")
        return quiz
