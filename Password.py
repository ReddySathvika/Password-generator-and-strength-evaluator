import string
import random

def evaluate_password_strength(password):
    strength = 0
    suggestions = []

    # Check length
    if len(password) >= 12:
        strength += 2
    elif len(password) >= 8:
        strength += 1
    else:
        suggestions.append("Make your password at least 12 characters long.")
    
    # Check for character types
    if any(c.islower() for c in password):
        strength += 1
    else:
        suggestions.append("Add lowercase letters.")
        
    if any(c.isupper() for c in password):
        strength += 1
    else:
        suggestions.append("Add uppercase letters.")
        
    if any(c.isdigit() for c in password):
        strength += 1
    else:
        suggestions.append("Add numbers.")
        
    if any(c in string.punctuation for c in password):
        strength += 1
    else:
        suggestions.append("Add special characters (e.g., !, @, #, $).")
    
    # Avoid common passwords
    common_passwords = ["password", "123456", "qwerty", "abc123", "letmein"]
    if password.lower() in common_passwords:
        suggestions.append("Avoid common passwords like 'password' or '123456'.")
        strength = 0

    # Overall strength evaluation
    if strength >= 6:
        rating = "Strong"
    elif strength >= 4:
        rating = "Moderate"
    else:
        rating = "Weak"

    return rating, suggestions


def generate_secure_password(length=16):
    if length < 12:
        print("Warning: It's recommended to use at least 12 characters for better security.")
        length = 12

    characters = string.ascii_letters + string.digits + string.punctuation
    # Ensure at least one of each character type
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation),
    ]
    password += random.choices(characters, k=length - 4)
    random.shuffle(password)
    return ''.join(password)


def main():
    while True:
        print("\n--- Password Strength Evaluator ---")
        print("1. Check password strength")
        print("2. Generate a secure password")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            password = input("Enter your password: ")
            rating, suggestions = evaluate_password_strength(password)
            print(f"Password Strength: {rating}")
            if suggestions:
                print("Suggestions to improve your password:")
                for suggestion in suggestions:
                    print(f"- {suggestion}")
        elif choice == '2':
            try:
                length = int(input("Enter desired password length (min 12): "))
            except ValueError:
                length = 16
            password = generate_secure_password(length)
            print(f"Generated Password: {password}")
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()
