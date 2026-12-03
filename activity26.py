from activity25 import numbers
from activity25 import sum 
from activity25 import box
from activity25 import my_Factorial
import os

while True:
    print("Mini Menu")
    print("Select an option")
    print("1 - Triangle")
    print("2 - SUM")
    print("3 - Box")
    print("4 - Factorial")
    print("5 - Exit")
    choose = int(input("Which option to go --> "))
    
    if choose == 1:
        os.system('cls')
        print("Triangle")
        size = int(input("Size of Triangle --> "))
        numbers(size)
    elif choose == 2:
        os.system('cls')
        print("Simple Summation")
        num1 = int(input("number 1 --> "))
        num2 = int(input("number 2 --> "))
        print(f"the sum of {num1} and {num2} is {sum(num1, num2)}")
    elif choose == 3:
        os.system('cls')
        print("BOX")
        size = int(input("Size ng box --> "))
        box(size)
        continue
    elif choose == 4:
        os.system('cls')
        print("FACTORIAL")
        num = int(input("INPUT ANY NUMBER --> "))
        print(f"The factorial of {num} is {my_Factorial(num)}")
        continue
    elif choose == 5:
        os.system('cls')
        print("SYSTEM EXIT")
        break
    else:
        print("INVALID CHOICE")
        continue
