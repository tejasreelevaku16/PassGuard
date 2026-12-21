from breach_checker import check_password_breach
import getpass
import math
import re
from pathlib import Path


# ---------------------------------
# WEEK 1: BASIC PASSWORD CHECKS
# ---------------------------------

def check_length(pw):
    length = len(pw)

    if length < 8:
        return 0
    elif length < 12:
        return 1
    elif length < 16:
        return 2
    else:
        return 3


def check_lowercase(pw):
    return any(c.islower() for c in pw)


def check_uppercase(pw):
    return any(c.isupper() for c in pw)


def check_digits(pw):
    return any(c.isdigit() for c in pw)


def check_symbols(pw):
    return any(not c.isalnum() for c in pw)


# ---------------------------------
# WEEK 2: ENTROPY CALCULATION
# ---------------------------------

def calculate_entropy(pw):
    pool_size = 0

    if check_lowercase(pw):
        pool_size += 26

    if check_uppercase(pw):
        pool_size += 26

    if check_digits(pw):
        pool_size += 10

    if check_symbols(pw):
        pool_size += 32

    if not pw or pool_size == 0:
        return 0

    entropy = len(pw) * math.log2(pool_size)

    return round(entropy, 2)


# ---------------------------------
# WEEK 2: COMMON PASSWORD DETECTION
# ---------------------------------

def check_common_password(pw):
    common_file = Path(__file__).with_name("common.txt")

    try:
        with open(common_file, "r", encoding="utf-8") as file:
            common_passwords = [
                word.strip().lower()
                for word in file
                if word.strip()
            ]

        password = pw.lower()

        return any(word in password for word in common_passwords)

    except FileNotFoundError:
        return False


# ---------------------------------
# WEEK 2: KEYBOARD SEQUENCE DETECTION
# ---------------------------------

def check_keyboard_sequence(pw):
    patterns = [
        "qwerty",
        "asdf",
        "zxcv",
        "1234",
        "9876",
        "qaz",
        "wsx"
    ]

    password = pw.lower()

    return any(pattern in password for pattern in patterns)


# ---------------------------------
# WEEK 2: REPEATED CHARACTER DETECTION
# ---------------------------------

def check_repeated_characters(pw):
    for i in range(len(pw) - 2):
        if pw[i] == pw[i + 1] == pw[i + 2]:
            return True

    return False


# ---------------------------------
# WEEK 2: YEAR PATTERN DETECTION
# ---------------------------------

def check_year_pattern(pw):
    years = re.findall(r"(?:19|20)\d{2}", pw)

    return len(years) > 0


# ---------------------------------
# PASSWORD PATTERN ANALYSIS
# ---------------------------------

def get_pattern_warnings(pw):
    warnings = []

    if check_common_password(pw):
        warnings.append("Common password word detected.")

    if check_keyboard_sequence(pw):
        warnings.append("Keyboard or number sequence detected.")

    if check_repeated_characters(pw):
        warnings.append("Repeated characters detected.")

    if check_year_pattern(pw):
        warnings.append("Year pattern detected.")

    return warnings


# ---------------------------------
# PASSWORD SCORING
# ---------------------------------

def calculate_score(pw):
    score = 0

    # Original Week 1 scoring
    score += check_length(pw)

    if check_lowercase(pw):
        score += 1

    if check_uppercase(pw):
        score += 1

    if check_digits(pw):
        score += 1

    if check_symbols(pw):
        score += 1

    # Week 2: Pattern penalties
    if check_common_password(pw):
        score -= 2

    if check_keyboard_sequence(pw):
        score -= 2

    if check_repeated_characters(pw):
        score -= 1

    if check_year_pattern(pw):
        score -= 1

    return max(0, score)


def get_strength(score):
    if score <= 2:
        return "Weak"
    elif score <= 5:
        return "Medium"
    else:
        return "Strong"


# ---------------------------------
# PASSWORD SUGGESTIONS
# ---------------------------------

def get_suggestions(pw):
    suggestions = []

    if len(pw) < 12:
        suggestions.append("Use at least 12 characters.")

    if not check_lowercase(pw):
        suggestions.append("Add at least one lowercase letter.")

    if not check_uppercase(pw):
        suggestions.append("Add at least one uppercase letter.")

    if not check_digits(pw):
        suggestions.append("Add at least one number.")

    if not check_symbols(pw):
        suggestions.append("Add at least one special symbol.")

    if check_common_password(pw):
        suggestions.append("Avoid common dictionary words.")

    if check_keyboard_sequence(pw):
        suggestions.append("Avoid keyboard and number sequences.")

    if check_repeated_characters(pw):
        suggestions.append("Avoid repeating the same character.")

    if check_year_pattern(pw):
        suggestions.append("Avoid using years in your password.")

    return suggestions


# ---------------------------------
# DISPLAY PASSWORD ANALYSIS
# ---------------------------------


def analyze_password(pw):
    score = calculate_score(pw)
    strength = get_strength(score)
    entropy = calculate_entropy(pw)
    warnings = get_pattern_warnings(pw)
    suggestions = get_suggestions(pw)

    # Check whether the password appeared in known breaches
    breach_result = check_password_breach(pw)

    print("\n========== PASSGUARD ==========")
    print("Password Score:", score, "/ 7")
    print("Password Strength:", strength)
    print("Estimated Entropy:", entropy, "bits")

    print("\n========== BREACH CHECK ==========")

    if breach_result["status"] == "breached":
        print("Breach Status: BREACHED")
        print("Times Found:", breach_result["count"])
        print("Warning: Do not use this password.")
    elif breach_result["status"] == "not_found":
        print("Breach Status: Not found in known breaches.")
        print("No matching breach record was returned.")
    else:
        print("Breach Status: Check unavailable.")
        print(breach_result["message"])

    if warnings:
        print("\nDetected Patterns:")
        for warning in warnings:
            print("-", warning)
    else:
        print("\nNo common patterns detected.")

    if suggestions:
        print("\nSuggestions to improve:")
        for tip in suggestions:
            print("-", tip)
    else:
        print("\nYour password meets all basic checks!")

    print("===============================")

# ---------------------------------
# MAIN FUNCTION
# ---------------------------------

def main():
    print("===============================")
    print("       WELCOME TO PASSGUARD")
    print("===============================")

    password = getpass.getpass("Enter your password: ")

    analyze_password(password)


if __name__ == "__main__":
    main()
