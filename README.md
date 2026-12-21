# 🔐 PassGuard – Password Strength Checker

## 📌 About the Project

PassGuard is a command-line Python application that evaluates password strength using password length, character variety, estimated entropy, and predictable password patterns.

It identifies common password words, keyboard sequences, repeated characters, and year patterns to help users understand potential password weaknesses.

## ✨ Features

### Week 1 – Basic Password Analysis
- Password length evaluation.
- Lowercase letter detection.
- Uppercase letter detection.
- Number detection.
- Special character detection.
- Password strength classification (Weak, Medium, Strong).
- Suggestions for improving password strength.
- Hidden password input using Python's `getpass` module.

### Week 2 – Advanced Password Analysis
- Password entropy estimation in bits.
- Common password detection using `common.txt`.
- Keyboard sequence detection (e.g., `qwerty`, `1234`).
- Repeated character detection (e.g., `aaaa`).
- Year pattern detection (e.g., `1999`, `2024`).
- Pattern-based score penalties.
- Detailed password warnings and improvement suggestions.
- Automated unit testing using `pytest`.

## 🛠️ Technologies Used

- Python 3
- pytest
- getpass module
- math module
- re module
- pathlib module
- VS Code
- Git and GitHub

## ⚙️ How It Works

PassGuard evaluates passwords using five basic checks:

| Criteria | Maximum Points |
|---|---:|
| Length | 3 |
| Lowercase | 1 |
| Uppercase | 1 |
| Digits | 1 |
| Symbols | 1 |
| **Total** | **7** |

### Strength Classification

- 0–2: Weak
- 3–5: Medium
- 6–7: Strong

Pattern detection applies penalties to the basic score:

| Detected Pattern | Penalty |
|---|---:|
| Common password word | -2 |
| Keyboard or number sequence | -2 |
| Repeated characters | -1 |
| Year pattern | -1 |

The final score cannot fall below zero.

### Password Entropy

PassGuard estimates password entropy using:

`Entropy = Length × log2(Character Pool Size)`

The character pool is estimated from the character types present in the password:

- Lowercase letters: 26
- Uppercase letters: 26
- Digits: 10
- Special characters: 32

Entropy is displayed in bits as an estimate of theoretical guessing difficulty. It assumes randomly selected characters and does not account for predictable human password choices. Pattern detection provides additional checks for this reason.

## 📁 Project Structure

```text
PassGuard/
│
├── passguard.py
├── common.txt
├── test_passguard.py
├── README.md
├── .gitignore
├── .github/
└── venv/
```

## 🚀 How to Run

1. Clone the repository:

   `git clone YOUR_GITHUB_REPOSITORY_URL`

2. Navigate to the project directory:

   `cd PassGuard`

3. Create a virtual environment:

   `py -m venv venv`

4. Activate the environment:

   `.\venv\Scripts\Activate.ps1`

5. Install pytest:

   `py -m pip install pytest`

6. Run the application:

   `py passguard.py`

7. Run automated tests:

   `py -m pytest -v`

## 🧪 Testing

PassGuard includes automated unit tests using pytest.

The test suite covers:

- Password length validation.
- Character variety checks.
- Entropy calculation.
- Common password detection.
- Keyboard sequence detection.
- Repeated character detection.
- Year pattern detection.
- Weak password classification.
- Medium password classification.
- Strong password classification.

**Current test result: 10 passed.**

## 🔒 Security and Ethical Notice

This project is intended for local password-strength evaluation and educational purposes only.

PassGuard does not store or print the password entered by the user.

Testing, scanning, or attempting to access systems without ownership or explicit permission is illegal and unethical.

## ⚠️ Limitations

- The scoring system is an educational heuristic, not a standardized security measurement.
- Entropy is a theoretical estimate and may overstate the strength of predictable passwords.
- Pattern detection uses a limited collection of known patterns.
- It does not currently check against online compromised-password databases.
- It does not guarantee protection against password guessing or account compromise.

## 👩‍💻 Author

Teja Sree Levaku

## 📚 Learning Outcomes

- Python functions and modular programming.
- String handling and character validation.
- Password entropy fundamentals.
- Regular expressions and pattern detection.
- File handling in Python.
- Unit testing using pytest.
- Secure terminal input.
- Git and GitHub workflow.
