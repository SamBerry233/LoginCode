Python 3.9.13 (tags/v3.9.13:6de2ca5, May 17 2022, 16:36:42) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> import random
import string

def PasswordGenerator():
    # Ask the user how long the password should be
    while True:
        try:
            length = int(input("Enter password length (minimum 10): "))
            if length < 10:
                print("Password must be at least 10 characters long.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    # Characters we can use: letters, digits, punctuation
    characters = string.ascii_letters + string.digits + string.punctuation

    # Generate password
    password = ""
    for _ in range(length):
        password += random.choice(characters)

    print("Your random password is:", password)

# Run program
PasswordGenerator()
