import random
import string

characters=""
password=""

lower=input("Include lowercase letters? (y/n):")
upper=input("Include uppercase letters? (y/n):")
numbers=input("Include numbers? (y/n):")
symbols=input("Include symbols? (y/n):")

if lower == 'y':
    characters += string.ascii_lowercase
    password += random.choice(string.ascii_lowercase)

if upper == 'y':
    characters += string.ascii_uppercase
    password += random.choice(string.ascii_uppercase)

if numbers == 'y':
    characters += string.digits
    password += random.choice(string.digits)

if symbols == 'y':
    characters += string.punctuation
    password += random.choice(string.punctuation)

length=int(input("Enter the password length:"))

if length < 8:
    print("Password should be atleast 8 characters")

elif characters == "":
    print("Select at least one character type")

else:
    while len(password) < length:
        password += random.choice(characters)

    password = "".join(random.sample(password,len(password)))

    strength = 0

    if len(password)>=8:
        strength +=1

    if any(char.isupper() for char in password):
        strength += 1

    if any(char.islower() for char in password):
        strength += 1

    if any(char.isdigit() for char in password):
        strength += 1

    if any(char in string.punctuation for char in password):
        strength += 1

    if strength <=2:
        result="Weak"

    elif strength <=4:
        result="Medium"

    else:
        result="Strong"

    print("Generated Password:",password)
    print("Password Strength:",result)