# 🔐 PassGuard – Password Strength Checker

## 📌 About the Project

PassGuard is a command-line Python application that evaluates password strength based on length and character variety.

It provides a strength score and actionable recommendations to help users improve their password security.

## ✨ Features

- Password length evaluation.
- Lowercase letter detection.
- Uppercase letter detection.
- Number detection.
- Special character detection.
- Password strength classification (Weak, Medium, Strong).
- Personalized suggestions for improvement.
- Hidden password input using Python's `getpass` module.

## 🛠️ Technologies Used

- Python 3
- getpass module
- VS Code
- Git and GitHub

## ⚙️ How It Works

PassGuard evaluates passwords using five checks:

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

These are educational scoring rules, not a guarantee of real-world password security.

## 🚀 How to Run

1. Clone the repository.
2. Navigate to the project directory.
3. Create a virtual environment:

   `py -m venv venv`

4. Activate the environment:

   `.\venv\Scripts\Activate.ps1`

5. Run the application:

   `python passguard.py`

## 🔒 Security and Ethical Notice

This project is intended for local password-strength evaluation only.

Testing, scanning, or attempting to access systems without ownership or explicit permission is illegal and unethical.

PassGuard does not store or print the password entered by the user.

## ⚠️ Limitations

- The scoring system is a basic educational heuristic.
- It does not guarantee that a password is resistant to guessing or compromise.
- It does not currently check against known compromised-password databases.

## 👩‍💻 Author

Teja Sree Levaku

## 📚 Learning Outcomes

- Python functions and conditional statements.
- String handling and character validation.
- Password security fundamentals.
- Secure terminal input.
- Basic Git and GitHub workflow.