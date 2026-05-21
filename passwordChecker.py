import random
import string

print("Password checker")
print("Your password MUST contain: \n8+ characters \n1+ special characters\n1+ capital letters\n")
password = input("Enter password: ")
special_character_list = ["!", "@", "#", "$", "%", "^", "&", "*"]


def check_password(password):
    def password_length(password):
        if len(password) < 8:
            return False
        else:
            return True

    def special_character(password):
        if not any(char in special_character_list for char in password):
            return False
        else:
            return True

    def capital_letter(password):
        if not any(char.isupper() for char in password):
            return False
        else:
            return True

    def password_alternatives(password):

        password_alternative = password
        if not password_length(password):
                for i in range(8 - len(password)):
                    password_alternative += random.choice(string.ascii_letters)

        if not special_character(password_alternative):
            password_alternative = password_alternative + random.choice(special_character_list)

        if not capital_letter(password_alternative):
            password_alternative = password_alternative[0].upper() + password_alternative[1:]

        return password_alternative

    if password_length(password) and special_character(password) and capital_letter(password):
        return True
    else:
        return password_alternatives(password)


result = check_password(password)
if result == True:
    print("Password is valid")
else:
    print("Password is not valid")
    print("I made you this alternative: " + result)