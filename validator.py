import re


def validator(text, pattern):
    if re.fullmatch(pattern, text):
        return True
    else:
        return False


name_pattern = r"[a-zA-Z]+"
lastname_pattern = r"[a-zA-Z]+"
phone_pattern = r"09[0-9]{9}"
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"


name = input("Enter your name: ")
lastname = input("Enter your lastname: ")
phone = input("Enter your phone number: ")
email = input("Enter your email: ")


print("--- Validation Results ---")


if validator(name, name_pattern):
    print("Name: Valid")
else:
    print("You can't use numbers or special characters in your name.")


if validator(lastname, lastname_pattern):
    print("Lastname: Valid")
else:
    print("You can't use numbers or special characters in your lastname.")


if validator(phone, phone_pattern):
    print("Phone: Valid")
else:
    print("Phone number must contain exactly 11 digits and start with 09.")


if validator(email, email_pattern):
    print("Email: Valid")
else:
    print("Invalid email address!")
