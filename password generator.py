import random
import string

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

print("Welcome to the Password Generator!")
length = int(input("Enter the desired password length: "))

if length < 6:
    print("Password length should be at least 6 characters for better security.")
else:
    new_password = generate_password(length)
    print(f"Your generated password is: {new_password}")

