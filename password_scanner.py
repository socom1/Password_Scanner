import re

def check_password_strength(password):
    """
    Checks the strength of a given password based on several criteria.
    Returns a score and a list of feedback messages.
    """
    score = 0
    feedback = []

    # Criteria 1: Length
    if len(password) < 8:
        feedback.append("Password is too short. It should be at least 8 characters long.")
    elif len(password) >= 12:
        score += 2
        feedback.append("Good length.")
    else:
        score += 1
        feedback.append("Acceptable length.")

    # Criteria 2: Uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    # Criteria 3: Lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    # Criteria 4: Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    # Criteria 5: Special characters
    if re.search(r"[ !#$%&'()*+,-./:;<=>?@[\]^_`{|}~]", password):
        score += 1
    else:
        feedback.append("Add special characters (e.g., !, @, #).")

    return score, feedback

def main():
    print("--- Password Strength Scanner ---")
    password = input("Enter a password to scan: ")
    
    score, feedback = check_password_strength(password)
    
    print("\n--- Results ---")
    print(f"Score: {score}/6")
    
    if score >= 5:
        print("Rating: Strong")
    elif score >= 3:
        print("Rating: Moderate")
    else:
        print("Rating: Weak")
        
    print("\nFeedback:")
    for item in feedback:
        print(f"- {item}")

if __name__ == "__main__":
    main()
