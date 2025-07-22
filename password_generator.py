import random
import string

#1

# def generate_password(pass_lenght,has_digit=False,has_special=False):

#     characters=string.ascii_letters
#     special=string.punctuation
#     numbers=string.digits
#     if has_digit:
#         characters+=numbers
#     if has_special:
#         characters+=special

#     h_digit=False
#     h_special=False
#     pwd=""

#     while not h_digit or not h_special or pass_lenght>len(pwd):
#         new_char=random.choice(characters)
#         pwd+=new_char
#         if has_digit==False:
#             h_digit=True
#         else:
#             for char in pwd:
#                 if char.isdigit():
#                     h_digit=True
#                     break
#         if has_special==False:
#             h_special=True
#         else:
#             for char in pwd:
#                 if char in special:
#                     h_special=True
#                     break
#     return pwd

# pass_length=int(input("Enter the length of your password : "))
# want_number=input("Do you want numbers in your password? (yes/no):").lower()=="yes"
# want_special=input("Do you want special characters? (yes/no): ").lower()=="yes"
# print(generate_password(pass_length,want_number,want_special))



#2

def generate_password(min_length, digit=False, special=False):

    characters = string.ascii_letters
    special_chars = string.punctuation
    numbers_chars = string.digits
    if digit:
        characters += numbers_chars
    if special:
        characters += special_chars
    pwd = ""
    has_special = False
    has_digit = False
    cetare = False
    while cetare == False or min_length > len(pwd):
        new = random.choice(characters)
        pwd += new

        if new in numbers_chars:
            has_digit = True
        elif new in special_chars:
            has_special = True
        cetare = True
        if digit==True and not has_digit:
            cetare = False
        if special==True and not has_special:
            cetare = False

    return pwd


pass_length = int(input("Enter the length of your password : "))
want_number = input("Do you want numbers in your password? (yes/no):").lower() == "yes"
want_special = input("Do you want special characters? (yes/no): ").lower() == "yes"
print(generate_password(pass_length, want_number, want_special))
