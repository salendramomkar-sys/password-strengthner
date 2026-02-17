 import re

def check_password_strength(password: str) -> str:
    # Criteria
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    # Score calculation
    score = 5 - sum([length_error, digit_error, uppercase_error, lowercase_error, symbol_error])

    # Strength levels
    if score == 5:
        return "Strong ✅"
    elif 3 <= score < 5:
        return "Moderate ⚠️"
    else:
        return "Weak ❌"

if __name__ == "__main__":
    pwd = input("Enter a password to check: ")
    print("Password strength:", check_password_strength(pwd))
