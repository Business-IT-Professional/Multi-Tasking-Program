#..Median
import math
list_1 = [ 23, 45,45,54,56,34,56,23,25]
list_1.sort()
if len(list_1) %2 ==0:
    formula_1 = list_1[len(list_1)//2]
    formula_2 = list_1[len(list_1)//2-1]
    total = (formula_1+formula_2)//2
    print(f"The median of the given even list of the elements is: {total}")
else:
    formula_3 = list_1[len(list_1)//2]
    print(f"The median of the given odd number of the elements is: {formula_3}")
#..Mode
list_2 = [34,45,55,43,23,67,23,233, 45, 45]
drawer={}
for element in list_2:
    drawer.setdefault(element,0)
    drawer[element] = drawer[element] + 1
higher_value = max(drawer.values())
for element, val in drawer.items():
    if val == higher_value:
        print(f"Mode is = {element}")
        break
#Password Authenticator
import getpass
vir_dic = {"Charlos":"6767", "chris":"4578", "walliams":"3323"}
user_ii = input("Enter username :")
for names in vir_dic.keys():
    if user_ii ==  names:
        password = getpass.getpass("Enter the Password:")
        print(f"Welcome! {user_ii}")
        while password !=vir_dic.get(names):
            password = getpass.getpass("Enter the Password:")
            if password  == vir_dic.get(names):
                print(f"Welcome! {user_ii}")
                break
#..Mean
sum_1 = sum(list_1)
len_1 = len(list_1)
mean = sum_1//len_1
print(f"The Mean is: {mean} ")
#Number Guessing
import random
print("Hi! Welcome to Number Guessing Game")
get_guess = random.randrange(0,10)
user_guess = int(input("Guess the number:"))
limit = 0
if user_guess == get_guess:
    print("Wow! You Guessed it right")
else:
    print("Guess remaining: 5")
    while limit <5:
        limit = limit + 1
        user_guess = int(input("Guess the number:"))
        if user_guess == get_guess:
            print("Wow! You Guessed it right")
        if limit == 5:
            print("Guess remaining: 0")
            break
#Email Automation
import smtplib
import os
from dotenv import load_dotenv
load_dotenv()
password = os.getenv("PASS_WORD")


def email_automation():
    s_name = input("Enter the Sender Name:")
    s_email = input("Enter the Sender Email:")
    r_name = input("Enter the Recipient Name:")
    r_email = input("Enter the Recipient Email:")
    info = (f'''Hi!{r_name}, I hope you are doing well and fine, I {s_name} want to tell you something that
            you are pretty, cute, handsome, genius and clever''')
    connection = smtplib.SMTP("smtp.gmail.com", 587)
    connection.starttls()
    connection.login(s_email, password)
    connection.sendmail(s_email, r_email, info)
    print("Email Successfully Sent!")

email_automation()