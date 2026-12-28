import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if score >= 5:
        return "Strong Password"
    elif score >= 3:
        return "Medium Password"
    else:
        return "Weak Password"

def main():
    print("===== PASSWORD GENERATOR =====")

    length = int(input("Enter password length: "))

    if length < 8:
        print("Password must be at least 8 characters!")
        return

    password = generate_password(length)

    print("\nGenerated Password:", password)
    print("Password Strength:", check_strength(password))

if __name__ == "__main__":
    main()