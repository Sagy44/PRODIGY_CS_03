import string


def evaluate_password(password):
    feedback = []
    score = 0

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        feedback.append("Make it at least 12 characters long for better security.")
    else:
        feedback.append("Too short — use at least 8 characters (12+ recommended).")

    if any(ch.isupper() for ch in password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    if any(ch.islower() for ch in password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    if any(ch.isdigit() for ch in password):
        score += 1
    else:
        feedback.append("Add at least one number (0-9).")

    if any(ch in string.punctuation for ch in password):
        score += 1
    else:
        feedback.append("Add at least one special character (e.g. !@#$%^&*).")

    if score >= 6:
        strength = "Strong"
    elif score >= 4:
        strength = "Moderate"
    else:
        strength = "Weak"

    return strength, feedback


print("=== Password Complexity Checker ===")
print("A strong password should include:")
print("- At least 12 characters (minimum 8)")
print("- At least one uppercase letter (A-Z)")
print("- At least one lowercase letter (a-z)")
print("- At least one number (0-9)")
print("- At least one special character (e.g. !@#$%^&*)")

while True:
    password = input("\nEnter a password to check (or 'exit' to quit): ")
    if password.lower() == "exit":
        break

    strength, feedback = evaluate_password(password)
    print(f"Strength: {strength}")

    if not feedback:
        print("Your password meets all complexity criteria!")
        break

    print("Improvements needed:")
    for item in feedback:
        print(f"- {item}")
    print("Try again with a stronger password.")