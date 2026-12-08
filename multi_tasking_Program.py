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
