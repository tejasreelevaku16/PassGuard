
import pytest

from passguard import (
    check_length,
    check_lowercase,
    check_uppercase,
    check_digits,
    check_symbols,
    calculate_entropy,
    check_common_password,
    check_keyboard_sequence,
    check_repeated_characters,
    check_year_pattern,
    calculate_score,
    get_strength
)


# Test 1: Password length
def test_check_length():
    assert check_length("abc") == 0
    assert check_length("abcdefgh") == 1
    assert check_length("abcdefghijkl") == 2
    assert check_length("abcdefghijklmnop") == 3


# Test 2: Character variety
def test_character_checks():
    assert check_lowercase("hello")
    assert check_uppercase("HELLO")
    assert check_digits("12345")
    assert check_symbols("Hello!")


# Test 3: Entropy calculation
def test_calculate_entropy():
    assert calculate_entropy("Hello123!") > 0
    assert calculate_entropy("") == 0


# Test 4: Common password detection
def test_common_password():
    assert check_common_password("Password2024!")
    assert not check_common_password("MyUniquePass987!")


# Test 5: Keyboard sequence detection
def test_keyboard_sequence():
    assert check_keyboard_sequence("MyqwertyPass")
    assert not check_keyboard_sequence("MyUniquePass")


# Test 6: Repeated character detection
def test_repeated_characters():
    assert check_repeated_characters("Helloooo123")
    assert not check_repeated_characters("Hello123")


# Test 7: Year pattern detection
def test_year_pattern():
    assert check_year_pattern("Password2024!")
    assert not check_year_pattern("Password123!")


# Test 8: Weak password
def test_weak_password():
    assert get_strength(calculate_score("abc")) == "Weak"


# Test 9: Medium password
def test_medium_password():
    assert calculate_score("Password2024!") == 3
    assert get_strength(calculate_score("Password2024!")) == "Medium"


# Test 10: Strong password
def test_strong_password():
    password = "M7!vQ2#pL9@x"

    assert calculate_score(password) == 6
    assert get_strength(calculate_score(password)) == "Strong"
from unittest.mock import patch
from passguard import analyze_password


def test_passguard_handles_breach_api_failure(capsys):

    with patch(
        "passguard.check_password_breach",
        return_value={
            "status": "error",
            "message": "Unable to check password breaches."
        }
    ):
        analyze_password("StrongPassword123!")

    output = capsys.readouterr().out

    assert "Password Strength:" in output
    assert "Check unavailable" in output
    assert "Unable to check password breaches" in output