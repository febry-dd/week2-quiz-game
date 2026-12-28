"""Application controller for the terminal quiz game."""

import json
from pathlib import Path

from quiz import Quiz


class QuizGame:
    STATE_FILE = Path(__file__).resolve().parent / "state.json"

    def __init__(self):
        self.quizzes: list[Quiz] = self.default_quizzes()
        self.best_score: int | None = None
        self.load_state()

    @staticmethod
    def default_quizzes() -> list[Quiz]:
        """Return at least five original Python/IT quizzes."""
        return [
            Quiz("Which keyword defines a function in Python?",
                 ["func", "def", "function", "method"], 2),
            Quiz("Which data type stores an ordered, changeable collection?",
                 ["tuple", "set", "list", "bool"], 3),
            Quiz("What does JSON commonly store?",
                 ["Structured data", "Video files", "CPU instructions", "Network cables"], 1),
            Quiz("Which Git command creates a local repository?",
                 ["git push", "git clone", "git init", "git pull"], 3),
            Quiz("Which Python block handles an exception?",
                 ["if / else", "try / except", "for / while", "class / self"], 2),
            Quiz("What is the usual purpose of __init__ in a class?",
                 ["Delete an object", "Initialize object attributes", "Print a list", "Import a module"], 2),
        ]

    @staticmethod
    def read_number(prompt: str, minimum: int, maximum: int) -> int:
        """Keep asking until a non-empty integer in range is entered."""
        while True:
            raw = input(prompt).strip()
            if not raw:
                print("Input cannot be empty. Please try again.")
                continue
            try:
                number = int(raw)
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue
            if not minimum <= number <= maximum:
                print(f"Number must be between {minimum} and {maximum}.")
                continue
            return number

    def load_state(self) -> None:
        """Load state.json; recover safely if missing, malformed, or invalid."""
        if not self.STATE_FILE.exists():
            print("state.json not found. Starting with default quizzes.")
            return

        try:
            with self.STATE_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise ValueError("State root must be a JSON object.")

            raw_quizzes = data.get("quizzes")
            if not isinstance(raw_quizzes, list):
                raise ValueError("'quizzes' must be a list.")

            loaded_quizzes = [Quiz.from_dict(item) for item in raw_quizzes]
            raw_best = data.get("best_score")
            if raw_best is not None:
                if (not isinstance(raw_best, int) or isinstance(raw_best, bool)
                        or raw_best < 0 or raw_best > len(loaded_quizzes)):
                    raise ValueError("'best_score' is invalid.")

            self.quizzes = loaded_quizzes
            self.best_score = raw_best
            print("Saved data loaded successfully.")
        except (OSError, json.JSONDecodeError, ValueError, TypeError) as error:
            print(f"Could not read state.json ({error}). Restoring default quizzes.")
            self.quizzes = self.default_quizzes()
            self.best_score = None
            self.save_state()

    def save_state(self) -> bool:
        """Persist quizzes and best score as UTF-8 JSON."""
        data = {
            "quizzes": [quiz.to_dict() for quiz in self.quizzes],
            "best_score": self.best_score,
        }
        try:
            self.STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
            temporary_file = self.STATE_FILE.with_suffix(".json.tmp")
            with temporary_file.open("w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
                file.write("\n")
            temporary_file.replace(self.STATE_FILE)
            return True
        except OSError as error:
            print(f"Warning: could not save data: {error}")
            return False

    @staticmethod
    def show_menu() -> None:
        print("\n" + "=" * 42)
        print("          PYTHON & IT QUIZ GAME")
        print("=" * 42)
        print("1. Play Quiz")
        print("2. Add Quiz")
        print("3. Quiz List")
        print("4. Check Score")
        print("5. Exit")
        print("=" * 42)

    def play_quiz(self) -> None:
        if not self.quizzes:
            print("There are no quizzes yet. Add a quiz first.")
            return

        correct = 0
        total = len(self.quizzes)
        print(f"\nStarting quiz: {total} question(s).")
        for index, quiz in enumerate(self.quizzes, start=1):
            quiz.show(index)
            answer = self.read_number("Your answer (1-4): ", 1, 4)
            if quiz.check_answer(answer):
                print("Correct!")
                correct += 1
            else:
                print(f"Wrong. Correct answer: {quiz.answer}. {quiz.choices[quiz.answer - 1]}")

        score_percent = round((correct / total) * 100)
        print("\n" + "-" * 42)
        print(f"Result: {correct}/{total} correct ({score_percent}%).")
        print("-" * 42)

        if self.best_score is None or correct > self.best_score:
            self.best_score = correct
            print("New best score!")
            self.save_state()

    def add_quiz(self) -> None:
        print("\n=== Add New Quiz ===")

        question = input("Enter question: ").strip()

        if not question:
            print("Question cannot be empty.")
            return

        # Check duplicate question
        normalized_question = question.casefold()

        for quiz in self.quizzes:
            if quiz.question.casefold() == normalized_question:
                print("This question already exists!")
                return

        choices = []

        for i in range(4):
            choice = input(f"Choice {i + 1}: ").strip()

            if not choice:
                print("Choice cannot be empty.")
                return

            choices.append(choice)

        answer = self.read_number(
            "Correct answer (1-4): ",
            1,
            4
        )

        new_quiz = Quiz(question, choices, answer)

        if new_quiz.is_valid():
            self.quizzes.append(new_quiz)
            self.save_state()
            print("Quiz successfully added!")
        else:
            print("Invalid quiz data.")

        choices = []
        for index in range(1, 5):
            while True:
                choice = input(f"Choice {index}: ").strip()
                if choice:
                    choices.append(choice)
                    break
                print("Choice cannot be empty.")

        answer = self.read_number("Correct answer number (1-4): ", 1, 4)
        quiz = Quiz(question, choices, answer)
        if quiz.is_valid():
            self.quizzes.append(quiz)
            if self.save_state():
                print("Quiz added and saved successfully.")
            else:
                print("Quiz added in memory, but saving failed.")
        else:
            print("Quiz data is invalid; it was not added.")

    def show_quiz_list(self) -> None:
        print("\n--- Quiz List ---")
        if not self.quizzes:
            print("No quizzes available.")
            return
        for index, quiz in enumerate(self.quizzes, start=1):
            print(f"{index}. {quiz.question}")
            for choice_index, choice in enumerate(quiz.choices, start=1):
                print(f"   {choice_index}. {choice}")

    def check_score(self) -> None:
        print("\n--- Best Score ---")
        if self.best_score is None:
            print("No quiz has been played yet.")
        else:
            print(f"Best score: {self.best_score}/{len(self.quizzes)} correct "
                  f"(based on the current quiz collection).")

    def run(self) -> None:
        print("Welcome! Python & IT Quiz Game")
        while True:
            self.show_menu()
            choice = self.read_number("Choose (1-5): ", 1, 5)
            if choice == 1:
                self.play_quiz()
            elif choice == 2:
                self.add_quiz()
            elif choice == 3:
                self.show_quiz_list()
            elif choice == 4:
                self.check_score()
            elif choice == 5:
                self.save_state()
                print("Thank you for playing. Goodbye!")
                return


if __name__ == "__main__":
    game = QuizGame()
    game.run()
