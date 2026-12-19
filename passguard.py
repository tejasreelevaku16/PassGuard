import getpass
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

# Check for lowercase letters
def check_lowercase(pw):
    return any(c.islower() for c in pw)


# Check for uppercase letters
def check_uppercase(pw):
    return any(c.isupper() for c in pw)


# Check for digits
def check_digits(pw):
    return any(c.isdigit() for c in pw)


# Check for special characters
def check_symbols(pw):
    return any(not c.isalnum() for c in pw)


def calculate_score(pw):
    score = 0

    # Length score
    score += check_length(pw)

    # Character variety scores
    if check_lowercase(pw):
        score += 1

    if check_uppercase(pw):
        score += 1

    if check_digits(pw):
        score += 1

    if check_symbols(pw):
        score += 1

    return score

def get_strength(score):

    if score <= 2:
        return "Weak"

    elif score <= 5:
        return "Medium"

    else:
        return "Strong"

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

    return suggestions

def analyze_password(pw):
    score = calculate_score(pw)
    strength = get_strength(score)
    suggestions = get_suggestions(pw)

    print("\n========== PASSGUARD ==========")
    print("Password Score:", score, "/ 7")
    print("Password Strength:", strength)

    if suggestions:
        print("\nSuggestions to improve:")
        for tip in suggestions:
            print("-", tip)
    else:
        print("\nYour password meets all basic checks!")

    print("===============================")

def main():
    print("===============================")
    print("       WELCOME TO PASSGUARD")
    print("===============================")

    password = getpass.getpass("Enter your password: ")

    analyze_password(password)


if __name__ == "__main__":
    main()

