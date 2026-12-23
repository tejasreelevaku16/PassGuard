# 🔐 PassGuard – Password Strength & Breach Checker

PassGuard is a Python-based password security analysis tool that evaluates password strength, identifies predictable patterns, estimates password entropy, and checks whether a password has appeared in known data breaches.

The project combines fundamental password security concepts with practical cybersecurity techniques, including hashing, k-anonymity, API integration, exception handling, and automated testing.

## 🚀 Features

### Week 1 – Basic Password Strength Analysis
- Checks password length.
- Detects lowercase and uppercase letters.
- Identifies numeric characters.
- Detects special symbols.
- Calculates a password strength score.
- Classifies passwords as Weak, Medium, or Strong.
- Provides suggestions for improving password strength.

### Week 2 – Advanced Password Analysis
- Estimates password entropy in bits.
- Detects common passwords using a local dictionary.
- Identifies keyboard and number sequences.
- Detects repeated characters.
- Identifies year patterns such as 1999 and 2024.
- Applies score penalties for predictable patterns.
- Provides additional security recommendations.

### Week 3 – Breached Password Detection
- Generates SHA-1 password hashes locally using Python's `hashlib`.
- Integrates the Have I Been Pwned (HIBP) Pwned Passwords Range API.
- Implements the k-anonymity approach for privacy-preserving breach checks.
- Sends only the first five characters of the SHA-1 hash.
- Compares the remaining hash suffix locally.
- Displays the number of known breach occurrences.
- Handles request timeouts and network errors gracefully.
- Uses mocked API responses for offline testing.
- Includes an offline integration test for the main application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| hashlib | SHA-1 hashing |
| requests | HTTP requests to HIBP API |
| re | Pattern detection |
| math | Entropy calculation |
| pytest | Automated testing |
| unittest.mock | Mocking network requests |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
PassGuard/
│
├── passguard.py
├── breach_checker.py
├── common.txt
├── test_passguard.py
├── test_breach_checker.py
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL.

### 2. Navigate to the project directory

```bash
cd PassGuard
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
python -m pip install requests pytest
```

## ▶️ Running PassGuard

Start the application using:

```bash
python passguard.py
```

PassGuard accepts password input using Python's `getpass` module, preventing the password from being visibly echoed while typing in a compatible terminal.

The application displays:

- Password score.
- Password strength.
- Estimated entropy.
- Detected predictable patterns.
- Improvement suggestions.
- Breach detection status.
- Number of known breach occurrences, when available.

## 🧠 How Password Entropy Is Estimated

PassGuard estimates password entropy using:

**Entropy = Password Length × log₂(Character Pool Size)**

The character pool is estimated based on the character categories present in the password.

| Character category | Pool size |
|---|---:|
| Lowercase letters | 26 |
| Uppercase letters | 26 |
| Digits | 10 |
| Special symbols | 32 |

The estimated entropy is calculated using Python's `math.log2()` function.

**Note:** This is an estimate based on assumed random character selection. It may overestimate the actual security of predictable or human-created passwords.

## 🔒 How Breach Detection Works

PassGuard uses the [Have I Been Pwned Pwned Passwords API](https://haveibeenpwned.com/Passwords) to check whether a password has appeared in known data breaches.

### Implementation workflow

1. The entered password is converted into an uppercase SHA-1 hash locally.
2. The hash is split into a five-character prefix and a remaining suffix.
3. Only the five-character prefix is sent to the HIBP range API.
4. The API returns matching hash suffixes and their occurrence counts.
5. PassGuard compares the returned suffixes locally.
6. If a match is found, the breach occurrence count is displayed.

### Understanding k-anonymity

The k-anonymity approach reduces the amount of information exposed during a password breach lookup.

Instead of sending the original password or its complete hash, PassGuard sends only the first five characters of the SHA-1 hash.

The remaining hash suffix stays on the local machine and is compared against the API response.

### Privacy and Security

- The original password is never sent to HIBP.
- The complete SHA-1 hash is never sent to HIBP.
- Only the first five hash characters are transmitted.
- The remaining hash suffix is compared locally.
- HTTPS is used for API communication.
- The `Add-Padding: true` request header helps reduce information leakage through response sizes.
- API requests use a timeout.
- Network failures are handled gracefully.

**Important:** SHA-1 is used here specifically because the HIBP range API requires it. It is not suitable as a password-storage hashing algorithm.

A password not found in the HIBP response is not guaranteed to be safe or uncompromised.

## 🧪 Running Automated Tests

PassGuard includes automated tests for password analysis, breach detection, and offline error handling.

Run the complete test suite:

```bash
python -m pytest -v
```

### Test coverage

**Password analysis tests:**
- Password length and character checks.
- Entropy calculation.
- Common password detection.
- Keyboard sequence detection.
- Repeated character detection.
- Year pattern detection.
- Weak, Medium, and Strong classifications.

**Breach detection tests:**
- Breached password detection.
- Passwords with no matching breach record.
- Verification that only the five-character hash prefix is sent.
- Timeout handling.
- Network connection error handling.
- HTTP error handling.
- Malformed API response handling.
- Request header and timeout verification.

**Offline integration testing:**
- Verifies that password analysis continues when the breach API is unavailable.
- Confirms that a friendly error message is displayed.
- Ensures that tests do not require a live API connection.

Network requests are mocked using `unittest.mock.patch`, allowing the automated test suite to run without an internet connection.

## 📌 Limitations

- Entropy is an estimate and does not represent guaranteed password randomness.
- Pattern detection uses predefined rules and may not identify every predictable password.
- HIBP only reports records available in its breach corpus.
- A network connection is required for live breach checks.
- An unavailable API does not mean that a password is safe.
- SHA-1 is used only for compatibility with the HIBP range API, not for secure password storage.
- K-anonymity reduces information disclosure but does not guarantee complete anonymity.

## 🎯 Project Objective

The objective of PassGuard is to understand and demonstrate practical password security concepts through Python programming.

The project explores password complexity, entropy estimation, predictable pattern detection, hashing, k-anonymity, API integration, exception handling, and automated testing.

## 👩‍💻 Developer

**Tejasree Levaku**

B.Tech – Computer Science and Engineering  
Cybersecurity Enthusiast

GitHub: [tejasreelevaku16](https://github.com/tejasreelevaku16)

---

*PassGuard is an educational cybersecurity project. It is intended to demonstrate password analysis and breach lookup concepts, not to replace a professional password security solution.*