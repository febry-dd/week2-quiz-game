# Python & IT Quiz Game — Mission 2

## Project overview
A terminal-based multiple-choice quiz game built with Python 3.10+ and the Python standard library. Players can answer quizzes, add questions, view the quiz collection, and check the best score. Data persists in `state.json`.

## Why this topic?
I chose Python and IT fundamentals because they are relevant to my learning and help me review programming concepts, data types, exceptions, classes, and Git.

## Requirements
- Python 3.10 or newer
- Git (for the repository workflow)
- VS Code (recommended)

## How to run
1. Extract this ZIP.
2. Open the extracted `mission2_quiz_game` folder in VS Code or a terminal.
3. Check Python: `python --version`
4. Run: `python main.py`

On Windows, if `python` is not recognized, try `py main.py`.

## Features
1. Play Quiz — answer each question and see the result.
2. Add Quiz — add a question with four choices and a correct answer from 1 to 4.
3. Quiz List — display all saved questions and choices.
4. Check Score — display the best number of correct answers.
5. Exit — save and close safely.
- Six initial quizzes about Python and IT.
- Input validation for empty, non-numeric, and out-of-range number input.
- Handles Ctrl+C and EOF safely at the application entry point.
- Recovers from missing or malformed `state.json`.
- UTF-8 JSON persistence.

## File structure
```text
mission2_quiz_game/
├── main.py
├── quiz.py
├── quiz_game.py
├── state.json
├── README.md
├── .gitignore
└── docs/
    └── screenshots/
```

## Data file: state.json
`state.json` is stored in the project root. It stores all quizzes and the best score. The required top-level keys are:
- `quizzes`: array of quiz objects. Each object has `question`, `choices` (four strings), and `answer` (integer 1–4).
- `best_score`: integer count of correct answers, or `null` before the first game.

Example:
```json
{
  "quizzes": [
    {
      "question": "Who created Python?",
      "choices": ["Guido", "Linus", "Bjarne", "James"],
      "answer": 1
    }
  ],
  "best_score": 1
}
```

## GitHub workflow checklist
The source code ZIP does not create a GitHub repository or fabricate commit history. Complete these steps in your own GitHub account to meet the mission's Git evidence requirements.

### Initial repository
Create an empty GitHub repository named `mission2-quiz-game`, then run in this folder:
```bash
git init
git add .
git commit -m "Chore: Initialize quiz game project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/mission2-quiz-game.git
git push -u origin main
```

### Suggested 10+ meaningful commits
Make a small, real change for each commit; do not create empty or misleading commits.
1. `Chore: Initialize quiz game project`
2. `Feat: Add Quiz model and validation`
3. `Feat: Add default Python and IT questions`
4. `Feat: Implement terminal menu`
5. `Feat: Implement quiz play flow`
6. `Feat: Add quiz creation`
7. `Feat: Display quiz list`
8. `Feat: Track and display best score`
9. `Feat: Persist game state in JSON`
10. `Fix: Handle invalid input and broken state file`
11. `Docs: Complete project README`

Because this ZIP contains the completed implementation, you can use the list as a planning guide for incremental commits in a development copy. Do not make empty commits just to reach the count.

### Branch and merge evidence
After the initial push, make a small feature or documentation improvement:
```bash
git checkout -b feature/improve-quiz-list
# Make a meaningful change in quiz_game.py or README.md
git add .
git commit -m "Feat: Improve quiz list display"
git checkout main
git pull origin main
git merge feature/improve-quiz-list
git push origin main
```

### Clone and pull practice
```bash
# Clone to a different directory
git clone https://github.com/YOUR_USERNAME/mission2-quiz-game.git mission2-quiz-game-clone
cd mission2-quiz-game-clone
# Make a small README edit, then:
git add README.md
git commit -m "Docs: Add clone practice note"
git push origin main

# Return to the original project directory in another terminal:
cd ../mission2_quiz_game
git pull origin main
```
Confirm the README change arrived in the original folder. This demonstrates clone and pull.

## Manual test checklist
- [ ] Run `python main.py`; menu appears.
- [ ] Enter ` 1 `; play starts.
- [ ] Enter `abc`, blank input, and `9` at a numeric prompt; each is rejected and prompted again.
- [ ] Add a quiz, exit, restart, and confirm it remains.
- [ ] Play and get a best score, exit, restart, and check the score.
- [ ] Rename/delete `state.json`, restart; default quizzes load.
- [ ] Temporarily replace `state.json` contents with `{`; restart; defaults are restored.
- [ ] Press Ctrl+C at a prompt; application exits safely.

## Automated tests
Run the automated unit tests from the project root:
```bash
python -m unittest discover -v
```

The tests cover quiz validation and serialization, numeric input validation,
legacy and invalid state loading, and quiz creation with save/rollback behavior.

## Submission items
Capture your own screenshots in `docs/screenshots/`:
- VS Code, Python version, and Git configuration
- Program menu
- Add quiz and quiz list
- Quiz play result
- Best score
- `git log --oneline --graph`

Write your own three-sentence reflection after testing: hardest part, how you solved it, and how Copilot helped. Do not claim screenshots, GitHub actions, or tests that you have not actually completed.
