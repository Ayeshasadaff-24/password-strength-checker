import re


def check_password_strength(password):
    """
    Evaluates the strength of a given password based on length
    and character variety, returning a score, rating, and feedback.
    """
    score = 0
    feedback = []

    # 1. Check minimum length (8 characters)
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    # 2. Check for uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # 3. Check for lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    # 4. Check for digits
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Include at least one number (0-9).")

    # 5. Check for special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-\[\]/+=~`]", password):
        score += 1
    else:
        feedback.append("Include at least one special character (e.g., !, @, #, $).")

    # Determine strength rating based on total score
    if score <= 2:
        rating = "WEAK"
    elif score in (3, 4):
        rating = "MEDIUM"
    else:
        rating = "STRONG"

    return score, rating, feedback


def main():
    print("=" * 45)
    print("       PASSWORD STRENGTH CHECKER")
    print("=" * 45)

    while True:
        user_password = input("\nEnter a password to check (or type 'exit' to quit): ")

        if user_password.lower() == "exit":
            print("Exiting Password Strength Checker. Stay secure!")
            break

        if not user_password:
            print("Password cannot be empty. Please try again.")
            continue

        score, rating, feedback = check_password_strength(user_password)

        print(f"\nScore  : {score}/5")
        print(f"Rating : {rating}")

        if feedback:
            print("Suggestions to improve:")
            for tip in feedback:
                print(f"  - {tip}")
        else:
            print("Great job! Your password meets all security criteria.")


if __name__ == "__main__":
    main()