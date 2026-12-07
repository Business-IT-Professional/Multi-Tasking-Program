#Median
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