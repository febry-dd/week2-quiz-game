"""
Mission 2 - Quiz Game
Topic: Python & IT Fundamentals
"""

from quiz_game import QuizGame


def main():
    game = QuizGame()

    try:
        game.run()

    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
        print("Saving data before exit...")
        game.save_state()
        print("Goodbye!")

    except EOFError:
        print("\nInput stream closed.")
        print("Saving data before exit...")
        game.save_state()
        print("Goodbye!")


if __name__ == "__main__":
    main()
