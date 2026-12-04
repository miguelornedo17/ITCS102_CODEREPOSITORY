
import os

name = input("What is your name?  ")
os.system('cls')
print(f"Hello {name}! \nInterested in Python?")

con = input("Do you want to learn python? --> ").lower()

def main_menu():
    while True:
        if con == "yes":
            os.system('cls')
            print(f"\n Let's Continue {name}")
            print("\n\tMain Menu")
            print("\n What do you want to learn")
            print("Print Statement        [1]")
            print("Variable               [2]")
            print("Operator               [3]")
            print("Functions              [4]")
            print("Conditional Statement  [5]")
            print("Loops                  [6]")
            print("List                   [7]")
            print("Activities             [8]")
            print("Code Challenge         [9]")
            print("Exit                   [0]")

            choose = int(input("Choose what you want --> "))

            if choose == 1:
                print_statements()
            elif choose == 2:
                variables()
            elif choose == 3:
                operators()
            elif choose == 4:
                functions()
            elif choose == 5:
                conditional()
            elif choose == 6:
                loops()
            elif choose == 7:
                lists()
            elif choose == 8:
                activities()
            elif choose == 9:
                code_challenge()
            elif choose == 0:
                print("\nTHANK YOU FOR USING THIS MENU!")
                break
            else:
                print("INVALID OPTION")
                return(main_menu)
        else:
            print("Enjoy your Day!")
            break

def print_statements():
    while True:
        os.system('cls')
        print("The following are the Type of Print Statement\nChoose what you want to learn")
        print("Basic Print            [1]")
        print("Print with Separators  [2]")
        print("Print with End         [3]")
        print("Print with f-Strings   [4]")
        print("Escape Characters      [5]")
        print("Exit                   [0]")

        choice = int(input("Select a number --> "))

        if choice == 1:
            print1()
        elif choice == 2:
            print2()
        elif choice == 3:
            print3()
        elif choice == 4:
            print4()
        elif choice == 5:
            print5()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
            continue

        print("\n\n")

        if not ans():
            break
        
def variables():
    while True:
        os.system('cls')
        print("The following are the Type of Variable\nChoose what you want to learn")
        print("String Variable        [1]")
        print("Integer Variable       [2]")
        print("Float Variable         [3]")
        print("Boolean Variable       [4]")
        print("Multiple Assignment    [5]")
        print("Exit                   [0]")

        choice = int(input("Select a number --> "))
        if choice == 1:
            var1()
        elif choice == 2:
            var2()
        elif choice == 3:
            var3()
        elif choice == 4:
            var4()
        elif choice == 5:
            var5()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        if not ans():
            break

def operators():
    while True:
        os.system('cls')
        print("The following are the Type of Operators\nChoose what you want to learn")
        print("Arithmetic Operators [1]")
        print("Assignment Operators [2]")
        print("Comparison Operatos  [3]")
        print("Exit                 [0]")

        choice = int(input("Select a number --> "))
        if choice == 1:
            op1()
        elif choice == 2:
            op2()
        elif choice == 3:
            op3()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        if not ans():
            break

def functions():
    while True:
        os.system('cls')
        print("The following are the Type of Functions\nChoose what you want to learn")
        print("Arithmetic Functions [1]")
        print("Defined Functions    [2]")
        print("Exit                 [0]")

        choice = int(input("Select a number --> "))
        if choice == 1:
            func1()
        elif choice == 2:
            func2()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break            
        else:
            print("INVALID INPUT")
        print("\n\n")
        if not ans():
            break 
        
def conditional():
    while True:
        os.system('cls')
        print("The following are the Type of Conditional\nChoose what you want to learn")
        print("\"if\" STATEMENT          [1]")
        print("\"elif-else\" STATEMENT   [2]")
        print("\"if-else\" STATEMENT     [3]")
        print("\"NESTED\" STATEMENT      [4]")
        print("Exit                      [0]")

        choice = int(input("Select a number --> "))
        if choice == 1:
            condi1()
        elif choice == 2:
            condi2()
        elif choice == 3:
            condi3()
        elif choice == 4:
            condi4()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        if not ans():
            break  


def loops():
    while True:
        os.system('cls')
        print("The following are the Type of Loops\nChoose what you want to learn")
        print("For Loops       [1]")
        print("While Loops     [2]")
        print("Nested Loops    [3]")
        print("Exit            [0]")

        choice = int(input("Select a number --> "))
        if choice == 1:
            loop1()
        elif choice == 2:
            loop2()
        elif choice == 3:
            loop3()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        if not ans():
            break 

def lists():
    while True:
        os.system('cls')
        print("The following are the Type of Lists\nChoose what you want to learn")
        print("Single List [1]")
        print("Mixed List  [2]")
        print("Append      [3]")
        print("Exit        [0]")

        choice = int(input("Select a number --> "))
        if choice == 1:
            list1()
        elif choice == 2:
            list2()
        elif choice == 3:
            list3()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        if not ans():
            break 
        
def activities():
    while True:
        os.system('cls')
        print("he following are the Type of Activities\nChoose what you want to see")
        print("Activity 1 [1]")
        print("Activity 2 [2]")
        print("Activity 3 [3]")
        print("Activity 4 [4]")
        print("Activity 5 [5]")
        print("Activity 6 [6]")
        print("Activity 7 [7]")
        print("Activity 8 [8]")
        print("Activity 9 [9]")
        print("Activity 10 [10]")
        print("Activity 11 [11]")
        print("Activity 12 [12]")
        print("Activity 13 [13]")
        print("Activity 14 [14]")
        print("Activity 15 [15]")
        print("Activity 16 [16]")
        print("Activity 17 [17]")
        print("Activity 18 [18]")
        print("Activity 19 [19]")
        print("Activity 20 [20]")
        print("Activity 21 [21]")
        print("Activity 22 [22]")
        print("Activity 23 [23]")
        print("Activity 24 [24]")
        print("Activity 25 [25]")
        print("Activity 26 [26]")
        print("Exit         [0]")


        choice = int(input("Select a activity --> "))
     
        if choice == 1:
            act1()
        elif choice == 2:
            act2()
        elif choice == 3:
            act3()
        elif choice == 4:
            act4()
        elif choice == 5:
            act5()
        elif choice == 6:
            act6()
        elif choice == 7:
            act7()
        elif choice == 8:
            act8()
        elif choice == 9:
            act9()
        elif choice == 10:
            act10()
        elif choice == 11:
            act11()
        elif choice == 12:
            act12()
        elif choice == 13:
            act13()
        elif choice == 14:
            act14()
        elif choice == 15:
            act15()
        elif choice == 16:
            act16()
        elif choice == 17:
            act17()
        elif choice == 18:
            act18()
        elif choice == 19:
            act19()
        elif choice == 20:
            act20()
        elif choice == 21:
            act21()
        elif choice == 22:
            act22()
        elif choice == 23:
            act23()
        elif choice == 24:
            act24()
        elif choice == 25:
            act25()
        elif choice == 26:
            act26()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        if not ans():
            break 
        
def code_challenge():
    while True:
        os.system('cls')
        print("he following are the Type of Code Challenge\nChoose what you want to see")
        print("Code Challenge 1 [1]")
        print("Code Challenge 2 [2]")
        print("Code Challenge 3 [3]")
        print("Code Challenge 4 [4]")
        print("Code Challenge 5 [5]")
        print("Code Challenge 6 [6]")
        print("Code Challenge 7 [7]")
        print("Exit             [0]")


        choice = int(input("Select a Code Challenge --> "))

        if choice == 1:
            cc1()
        elif choice == 2:
            cc2()
        elif choice == 3:
            cc3()
        elif choice == 4:
            cc4()
        elif choice == 5:
            cc5()
        elif choice == 6:
            cc6()
        elif choice == 7:
            cc7()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        if not ans():
            break    
        
def ans():
    answer = input("Do you want to continue? yes/no  ").lower()

    if answer == "yes":
        return True
    elif answer == "no":
        return False
    else:
        print("Invalid Option")
        return ans()

def print1():
    print("This is Basic Print Statement")
    print("\nYou might wonder how this work\nIt works by putting your statement in the print just like this:")
    print("""print("Hello, World!")\nprint(123)\n\n# Output:\n# Hello, World!\n# 123""")

def print2():
    print("Do you want to separate your text?")
    print("\nThis might help you\nBy setting what should be the seperaation like Dash = -\n")
    print("""print("Kamatis", "Kabayo", "Kalabaw", sep=" - ")\n# Output: Kamatis - Kabayo - Kalabaw""")


def print3():
    print("Do you want to make your statement connect because you have many print? You can use Parameter")
    print("\nHow does it work?\nIt work by making your first print and second print be beside each other after the space or the parameter\nthat you set\n")
    print("""print("Hello", end=" ")\nprint("World!")\n# Output: Hello World!""")

def print4():
    print("Having a hard time to remember the format? f-String might help you")
    print("\nHow does it work?\nIt is a way to put variables directly inside a string (text).\n")
    print("""name = "Primo"\nage = 19\nprint(f"My name is {name} and I'm {age} years old.")\n# Output: My name is Primo and I'm 19 years old.""")

def print5():
    print("Let's learn Escape Characters")
    print("\nWant to have a new line? Use this:")
    print("""print("Line 1\\nLine 2")       # New line""")
    print("\nWant to have a Tab space?")
    print("""print("Column 1\\tColumn 2")   # Tab space""")
    print("\nWant to have a Double space?")
    print("""print("He said \\"Hello!\\"")    # Double quotes""")
    
def var1():
    print("\nHaving a hard time repeating the word you type beacouse it is long?\ntype it just one and used the String Variable")
    print("\nHow it works?\nIt is a variable that stores text, such as letters, words, sentences, and symbols.\n")
    print("""name = "Primo"\ngreeting = "Hello"\n\nprint(name)      # Output: Primo\nprint(greeting)  # Output: Hello""")
    print("\nRemember: Use (\" \") if it is a word")


def var2():
    print("Tired of repeating the same numbe? Or want to use it in different way? Make it a Integer Variable")
    print("\nHow it work?\nIt is a variable that stores whole numbers without decimal points:\n")
    print("""age = 20\nyear = 2026\n\nprint(age)   # Output: 20\nprint(year)  # Output: 2026""")
    print("\nRemember: This is for a Whole Number")

def var3():
    print("Having a difficult moments when repeating number with decimal? Use a Float Variable")
    print("\nHow does it work?\nIt a variable that stores a number with a decimal point\n")
    print("""price = 99.99\nheight = 5.7\n\nprint(price)   # Output: 99.99\nprint(height)  # Output: 5.7""")
    print("\nRemember: This is for a Number with Number with Decimal point")

def var4():
    print("You have a variable that answer True or False? Use a Boolean Variable")
    print("\nHow does it work?\nIt works by checking whether something is true or false\n")
    print("""is_student = True\nis_logged_in = False\n\nprint(is_student)    # Output: True\nprint(is_logged_in)  # Output: False""")
    print("\nRemember: This is for a the variable that answer True or False question")

def var5():
    print("Have so many variable? Try to use Multiple Variable Assignment")
    print("\nHow does it work?\nallows you to assign values to two or more variables in a single line of code.\n")
    print("""x, y, z = "Primo", "Chano", "Russ"\n\nprint(x)  # Output: Primo\nprint(y)  # Output: Chano\nprint(z)  # Output: Russ""")

def op1():
    print("Want to solve using the basic operators? Use Arithmetic Operators")
    print("\nHow does it work?\nIt used a symbols to perform mathematical calculations. They allow you to add, subtract, multiply, divide, and perform other mathematical operations using numbers or variables.\n")
    print("""a = 20\nb = 6\n\nprint(a + b)   # Addition: 26\nprint(a - b)   # Subtraction: 14\nprint(a * b)   # Multiplication: 120\nprint(a / b)   # Division: 3.3333333333333335\nprint(a % b)   # Modulus (Remainder): 2\nprint(a ** b)  # Exponentiation (Power): 64,000,000\nprint(a // b)  # Floor Division: 3""")

def op2():
    print("Need to use or update variable over and over? Use Assignment Operators")
    print("\nHow does it work?\nIt is used to assign values to variables or update the values already stored in them.\n")
    print("""x = 20\nx += 5   # Same as x = x + 5\nprint(x)  # Output: 25\n\nx -= 3   # Same as x = x - 3\nprint(x)  # Output: 22""")

def op3():
    print("Need to compare variable? Use Comparison Operators")
    print("\nHow does it work?\nIt is used to compare two values. They check whether a condition is true or false and return a Boolean result: True or False\n")
    print("""a = 5\nb = 30\n\nprint(a == b)  # Equal to: False\nprint(a != b)  # Not equal to: True\nprint(a > b)   # Greater than: False\nprint(a < b)   # Less than: True""")

def func1():
    print("Want to do math in python? Use Arithmetic Function")
    print("\nThere are different types of Arithmetic Function which are:")
    print("addition = a + b\nsubtraction = a - b\nmultiplication = a * b\ndivision = a / b\n")
    print("\nHow does it work?\nsymbols that tell Python what mathematical operation to perform. They allow you to calculate values using numbers or variables.\n")
    print("def calculate(a, b):\nprint(a + b)\nprint(a - b)\nprint(a * b)\nprint(a / b)\n\ncalculate(10, 5)\n Output: 15, 5, 50, 2.0")

def func2():
    print("Want to call variable again and again without typing because it is to long? Use Defined Function")
    print("\nHow does it work?\nworks by allowing you to create your own set of instructions that Python can execute whenever you call that function.\n")
    print("""def calculate_area(width, height):\nreturn width * height\n\nprint(calculate_area(10, 4))  \n#Output: 40""")

def condi1():
    print("The \"if\" Statement")
    print("\nHow does it work?\nis used to make a decision. It tells Python to execute a block of code only when a condition is True\n")
    print("age = 19\n if age >=18:\n\tprint(\"Access Granted.\")")

def condi2():
    print("The \"elif-else\" Statement")
    print("\nHow does it work?\nIt is used together with \"if\" to make decisions. They allow your program to check multiple conditions and choose which code to execute.\n")
    print("""age = 25\nif age <= 15:\n\tprint(\"Child\")\nelif age <= 19:\n\tprint(\"Teenager\")\nelse:\n\tprint(\"Adult\")""")

def condi3():
    print("The \"IF-ELSE\" Statement")
    print("\nHow does it work?\nIt is used to make a decision between two possible outcomes.\n")
    print("""age = 10\nif age <= 15:\n\tprint(\"Travel for free.\")\nelse:\n\tprint(\"Pay for ticket.\")""")
    
def condi4():
    print("The \"Nested\" Statement")
    print("\nHow does it work?\nIt allows your program to make another decision after the first condition has been checked.\n")
    print("""age = 60\nis_member = True\n\nif age >= 60:\n\tif is_member:\n\t\tprint(\"30% senior discount!\")\n\telse:\n\t\tprint(\"20% senior discount.\")""")

def loop1():
    print("Want to repeat the same pattern or condition? Use For Loop")
    print("\nHow does it work?\nIt is used to repeat a block of code a certain number of times or to go through each item in a sequence.\n")
    print("""for i in range(1, 10):\nprint(i)\n# Output: 1, 2, 3, 4, 5, 6, 7, 8, 9""")

def loop2():
    print("Want to set the limit on how many it repeat? Use While Loop")
    print("\nHow does it work?\nIt is used to repeat a block of code as long as a condition remains True\n")
    print("""count = 1\nwhile count <= 3:\n\tprint(count)\n\tcount += 1  # Output: 1, 2, 3""")

def loop3():
    print("Want to repeat for loop? Use Nested Loop")
    print("\nHow does it work?\nIt means placing one loop inside another loop. It allows you to repeat a set of instructions inside another repetition.\n")
    print("""for x in range(2):\nfor y in range(2):\n\tprint(x, y)  # Output: (0,0), (0,1), (1,0), (1,1)""")

def list1():
    print("Tired to set many variable but same elements? Use Single-Type List")
    print("\nHow does it work?\nIt allows you to store multiple values in one variable instead of creating a separate variable for every value.\n")
    print("""numbers = [10, 20, 30]\nfruits = ["Watermelon", "Orange", "Blue Bherry"]\n\nprint(fruits)  # Output: ['apple', 'banana', 'cherry']""")
    
def list2():
    print("Want to have a single variable but different element? Use Mixed-Type List")
    print("\nHow does it work?\nIt allows you to combine strings, integers, floats, and Boolean values in one list.\n")
    print("""mixed = [30, "Primo", 5.7, True]\nprint(mixed)\n# Output: [30, 'Primo', 5.7, True]""")

def list3():
    print("Want to insert a category or anything in the list? Try List Append")
    print("\nHow does it work?\nIt is used to add a new item to the end of a list\n")
    print("""Names = ["Mark", "John"]\nNames.append("Paul")\n\nprint(Names) \n# Output: ['Mark', 'John', 'Paul']""")
    
def act1():
    print("Miguel N. Ornedo\nMiguel N. Ornedo \nMiguel N. Ornedo\nMiguel N. Ornedo\nMiguel N. Ornedo \nMiguel N. Ornedo \nMiguel N. Ornedo\nMiguel N. Ornedo\nMiguel N. Ornedo\nMiguel N. Ornedo\n\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology \nBachelor of Science in Information Technology \nBachelor of Science in Information Technology\nBachelor of Science in Information Technology\nBachelor of Science in information Technology\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology")

def act2():
    print("Hello World")

def act3():
    myBirth = 17
    myAge = 19
    myFamily = 8

    #float
    myHeight = 171.4
    myMoney = 45.25
    Pie = 3.14

    #string
    name = "Miguel Nakpil Ornedo"
    myAddress = "Allarey S.T."
    message = "Hi World"

    #boolean
    is_student = True
    is_human = True
    is_relationship = True

    print("My name is", name)
    print("My place is at", myAddress)
    print("Currently I'm", myAge)

def act4():
    motto = "The Quick Brown \rFox Jump over \"The \\lazy Dog\". \n\t\t\tA negative mind would never give you positive life"
    print(motto)
    
def act5():
    a = 45
    b = 67 
    sum = a + b 
    diff = a - b 
    pro = a * b 
    exp = a**2
    quo = a/b
    modulus = a % b
    floordivision = a//b
    print("The sum of", a ," plus ", b ,"is", sum)
    print("The diff of ", a ," minus ", b ,"is", diff)
    print("The pro of ", a ," times ", b ,"is", pro)
    print("The result of", a,"raise to 2 is", exp)
    print("The quo of ", a ," divided ", b ,"is", quo)
    print("The percentage of ", a,"of", b,"is", modulus)
    print("The floor division of", a,"and", b,"is", floordivision)
    
def act6():
    x = eval(input("Enter a number --> ?"))

    total = x + 5

    print(type(x))
    
def act7():
    total = 0

    n1 = eval(input("Enter a digit ---> "))
    total += n1

    n2 = eval(input("Enter a digit ---> "))
    total -= n2

    n2 = eval(input("Enter a digit ---> "))
    total *= n2

    n2 = eval(input("Enter a digit ---> "))
    total //= n2

    n2 = eval(input("Enter a digit ---> "))
    total **= n2

    n2 = eval(input("Enter a digit ---> "))
    total *= n2

    n2 = eval(input("Enter a digit ---> "))
    total /= n2

    n2 = eval(input("Enter a digit ---> "))
    total %= n2

    n2 = eval(input("Enter a digit ---> "))
    total += n2

    n2 = eval(input("Enter a digit ---> "))
    total -= n2

    print("The sum is", total)
    
def act8():
    #concatenation = combining strings

    hobbies = "" #blank string

    h = input("What are your hobbies --> ")
    hobbies += h + ", "

    h = input("What else --> ")
    hobbies += h + ", "

    h = input("What else --> ")
    hobbies += h + ", "

    print("So, my hobbies are", hobbies)
    
def act9():
    x = 10
    y = 30

    test1 = 'Sample'
    test2 = 'sample'
    #1
    print( x > y )
    #2
    print( x < y )
    #3
    print( x == y )
    #4
    print( x <= y )
    #5
    print( x >= y )
    #6
    print( test1 == test2 )
    #7
    print( test1 != test2 )

def act10():
    a = 10
    b = 20
    c = 2

    print( a > b and a > c )
    print( a > b and a == c or a < b )
    
def act11():
    username = "Miguel"
    password = "migs"

    u = input("Input Username --> ")
    p = input("Input Password --> ")

    if username == u and password == p :
        print("ACCESS GRANTED")
    else :
        print("ACCESS DENIED")
        
def act12():
    import getpass

    username = "Miguel"
    password = "migs"

    u = input("Input Username --> ")
    p = getpass.getpass("Input Password --> ")

    if username == u and password == p :
        print("ACCESS GRANTED")
    else :
        print("ACCESS DENIED")
        
def act13():
    # write a python program that accepts age as integer 
    # after determine the age group label of the given age 

    age = int(input("Input AGE -->  "))

    if age >= 1 and age <= 5:
        print("INFANT")
    elif age >= 6 and age <= 12:
        print("KID")
    elif age >= 13 and age <= 19:
        print("TEENAGER")
    elif age >= 20 and age <= 29:
        print("EARLY ADULTHOOD")
    elif age >= 30 and age <= 45:
        print("ADULT")
    elif age >= 46 and age <= 59:
        print("ADVANCE ADULTHOOD")
    elif age >= 60 and age <= 150:
        print("SENIOR")
    else :
        print("INVALID")

def act14():
    #	age (integer) 
    #	is_employed (boolean) 
    #	credit_score (integer) 
    #	annual_income (float) 
    #	has_collateral (boolean) 

    age = int(input("Enter your age ---> "))
    is_employed = bool(input("Are you employed? (True/False) ---> "))
    credit_score = int(input("Entere your credit score --> "))
    annual_income = float(input("Enter your annual income ---> "))
    has_collateral = bool(input("Do you havr collateral ? (True/False) --->"))

    base_rate = 0.0
    if age >= 21 and is_employed == True :
        print("Applicant pass the baseline rewuirment")
        if credit_score >= 750:
            base_rate = 5.0
            print("You have a high vredit score")
            if annual_income >= 100000 :
                base_rate = 4.5
                print("You have a high annual and credit score:", base_rate)
            else:
                print("You have a high annual income and credit score", base_rate)
        elif credit_score >= 600 and credit_score < 750:
            base_rate = 8.0
            print("Youy have a medium credit score")
            if has_collateral == True:
                base_rate = 7.0
                print("You have medium annual income and credit score", base_rate)
            if annual_income < 40000 :
                base_rate = 9.5
                print("You have a medium annual income and credit score", base_rate)
        elif credit_score < 600 :
            print("Rejected: Credit score too low")
        else:
            pass
    else:
        print("Rejected: Fails baseline Criteria")
        
def act15():
    for Migs in range(30):
        print("Babagsak")
        print("papasa")
    print("siguro")
        
def act16():
    for bilang in range(1, 11, ):
        print(bilang, "-number")

def act17():
    for repeat in range(1, 12, 2):
        print(repeat, end="-")
        
def act18():
    for x in range(1, 10, 1):
        for y in range(10, 0, -1):
            print(x, end=" ")
        print("Migs")
        
def act19():
    for x in range(20, 1, -1):
        for y in range(1, x):
            print("*", end=" ")
        print(" ")
        
def act20():
    from getpass import getpass

    Name = "Migs"
    p = "Migs1723"

    isLogin = False

    while isLogin == False:
        username = input("Enter your username --> ")
        password = getpass("Enter your password --> ")

        if username == Name and password == p:
            print("Login Successful!")
            isLogin = True
        else:
            print("Invalid username or password. Please try again.")
            isLogin = False
            
def act21():
    sum = 0 

    continue_loop = True

    while continue_loop == True:
        x = int(input("Enter a number --> "))

        if x == 0:
            print("Loop Terminated")
            print("The sum is: ", sum)
            break
        else:
            print("Continue Looping")
            print("The current sum is: ", sum)
            sum += x
            continue 

def act22():
    fruit_basket = ["mansanas", "alatiris", "duhat", "atis", "pongkan", "dalandan", "sampalok"]
    print(fruit_basket)

    fruit_basket.append ("orange")
    fruit_basket.append ("kamatis")
    fruit_basket.append ("pinya")
    fruit_basket.append ("watermelon")
    fruit_basket.append ("ubas")
    print(fruit_basket)
    fruit_basket.insert (2, "rambutan")
    print(fruit_basket)

    # fruit_basket.pop (0)
    # print(fruit_basket)

    # fruit_basket.remove ("orange")
    # print(fruit_basket)

    print(fruit_basket[5])
    print(fruit_basket[0])
    print(fruit_basket[-1])
    print(fruit_basket[0:5])
    
def act23():
    shonen = []
    sci_fi = []
    adventure = []
    isekai = []
    romans = []
    yuri = []

    while True:
        ans = input("Do youwatch anime --> ").lower()

        if ans == "yes" :
            print("what kind of anime do you watch or read")
            print("1 shonen \n2 sci-fi\n3 adventure\n4 isekai\n5 romans \n6 yuri")

            choose = int(input("input --> "))
            if choose == 1:
                print("SHONEN")
                title = input("please input the title of the anime --> ")
                shonen.append(title)
                print("list of shonen")
                print(shonen)
                rev = input("Do you want to delete an entry? yes/no ").lower()
                if rev == "yes":
                    del_title = input("please input the title of the anime you want to delete --> ")
                    if del_title in shonen:
                        shonen.remove(del_title)
                        print("list of shonen")
                        print(shonen)
                    else:
                        print("title not found")
                con = input("Do you wish to continue yes/no ").lower()
                if con == "yes":
                    continue
                else:
                    break 
            elif choose == 2:
                print("sci_fi")
                title = input("please input the title of the anime --> ")
                sci_fi.append(title)
                print("list of sci_fi")
                print(sci_fi)
                rev = input("Do you want to delete an entry? yes/no ").lower()
                if rev == "yes":
                    del_title = input("please input the title of the anime you want to delete --> ")
                    if del_title in sci_fi:
                        sci_fi.remove(del_title)
                        print("list of sci_fi")
                        print(sci_fi)
                    else:
                        print("title not found")
                con = input("Do you wish to continue yes/no ").lower()
                if con == "yes":
                    continue
                else:
                    break
            elif choose == 3:
                print("adventure")
                title = input("please input the title of the anime --> ")
                adventure.append(title)
                print("list of adventure")
                print(adventure)
                rev = input("Do you want to delete an entry? yes/no ").lower()
                if rev == "yes":
                    del_title = input("please input the title of the anime you want to delete --> ")
                    if del_title in adventure:
                        adventure.remove(del_title)
                        print("list of adventure")
                        print(adventure)
                    else:
                        print("title not found")
                con = input("Do you wish to continue yes/no ").lower()
                if con == "yes":
                    continue
                else:
                    break
            elif choose == 4:
                print("isekai")
                title = input("please input the title of the anime --> ")
                isekai.append(title)
                print("list of isekai")
                print(isekai)
                rev = input("Do you want to delete an entry? yes/no ").lower()
                if rev == "yes":
                    del_title = input("please input the title of the anime you want to delete --> ")
                    if del_title in isekai:
                        isekai.remove(del_title)
                        print("list of isekai")
                        print(isekai)
                    else:
                        print("title not found")
                con = input("Do you wish to continue yes/no ").lower()
                if con == "yes":
                    continue
                else:
                    break
            elif choose == 5:
                print("romans")
                title = input("please input the title of the anime --> ")
                romans.append(title)
                print("list of romans")
                print(romans)
                rev = input("Do you want to delete an entry? yes/no ").lower()
                if rev == "yes":
                    del_title = input("please input the title of the anime you want to delete --> ")
                    if del_title in romans:
                        romans.remove(del_title)
                        print("list of romans")
                        print(romans)
                    else:
                        print("title not found")
                con = input("Do you wish to continue yes/no ").lower()
                if con == "yes":
                    continue
                else:
                    break
            elif choose == 6:
                print("yuri")
                title = input("please input the title of the anime --> ")
                yuri.append(title)
                print("list of yuri")
                print(yuri)
                rev = input("Do you want to delete an entry? yes/no ").lower()
                if rev == "yes":
                    del_title = input("please input the title of the anime you want to delete --> ")
                    if del_title in yuri:
                        yuri.remove(del_title)
                        print("list of yuri")
                        print(yuri)
                    else:
                        print("title not found")
                con = input("Do you wish to continue yes/no ").lower()
                if con == "yes":
                    continue
                else:
                    break
            else:
                print("INVALID choice")
                
def act24():
    route = ["Terminal", "Perez Park", "Pacific Mall"]
    passengers = []
    SEATS = 6
    FARE = 13
    total = 0

    while True:
        print()
        print("Sakay:", passengers)
        print(len(passengers), "of", SEATS, "seats")
        print("1 Sakay 2 Priority seat 3 Para po!")
        print("4 Baba sa pinto 5 Baba sa harap")
        print("6 Seat check 7 Balikan 8 exit")
        choice = input("Choice: ")

        if choice == "1":
            if len(passengers) == SEATS:
                print("Puno na!")
            else:
                name = input("Name --> ")
                passengers. append(name)
                total = total + FARE
                print(name, "boarded at the back")
        
        elif choice == "2":
            if len(passengers) == SEATS:
                print("Puno na!")
            else:
                name = input("Name --> ")
                passengers. insert(0, name)
                total = total + FARE
                print(name, "took the priority seat.")

        elif choice == "3":
            name = input("Who is getting off? ")
            if name is passengers:
                passengers.remove(name)
                print(name, "got off. Ingat")
            else:
                print(name, "is not on this jeep")

        elif choice == "4":
            if len(passengers) == 0 :
                print("the jeep is empty.")
            else :
                left = passengers.pop()
                print(left, "got off the door.")

        elif choice == "5":
            if len(passengers) == 0:
                print("The jeep is empty")
            else :
                front = passengers.pop()
                print(front, "got off the front")

        elif choice == "6":
            for i in range(len(passengers)):
                print("Seat", i + 1, passengers[1])

        elif choice == "7" :
            route.everse()
            print("Route:". route)

        elif choice == "8":
            print("Total fare today:", total)
            break

        else:
            print("Invalid Choice")
                
    
def act25():
    def numbers(size):
        for x in range (size):
            for y in range (size, 0, -1):
                print("*", end=" ")
            print()

    def sum(x, y):
        return x+y

    def box(size):
        for x in range(size + 1):
            for y in range (size + 1):
                if x == 0 or y == 0 or x == size or y == size:
                    print("*", end=" ")
                else :
                    print(" ", end=" ")
            print()

    def my_Factorial(number):
        fact = 1
        for x in range (number, 0, -1):
            fact *= x
        return fact

    numbers(10)
    numbers(5)
    numbers(8)

    print(sum(10, 5))
    print(sum(5, 20))
    print(sum(20, 10))

    box(6)
    box(10)

    print(my_Factorial(4))
    
def act26():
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

def cc1():
    #!/usr/bin/python3
    print("\t\t\t\t\t\t\t\t*\n\t\t\t\t\t\t\t*\t\t*\n\t\t\t\t\t\t*\t\t\t\t*\n\t\t\t\t\t* \t\t\t\t\t\t*\n\t\t\t\t* \t\t\tHi\\, My Name is \t\t\t* \n\t\t\t*\t\t\t\t\\\"Miguel\"\\\t\t\t\t\t*\n\t\t\t\t*\t\t\t\t\t\t\t\t*\n\t\t\t\t\t*\t\t\t\t\t\t*\n\t\t\t\t\t\t*\t\t\t\t*\n\t\t\t\t\t\t\t*\t\t*\n\t\t\t\t\t\t\t\t*")

def cc2():
    money = 1456
    money1 = 1456
    thousand = money//1000
    money = money-thousand*1000
    fivehundred = money//500
    money = money-fivehundred*500
    twohundred = money//200
    money = money-twohundred*200
    onehundred = money//100
    money = money-onehundred*100
    fifty = money//50
    money = money-fifty*50
    twenty = money//20
    money = money-twenty*20
    ten = money//10
    money = money-ten*10
    five = money//5
    money = money-five*5
    one = money//1
    money = money-one*1

    print("Money to Deposit -->", money)
    print("Money to Deposit -->", thousand)
    print("Money to Deposit -->", fivehundred)
    print("Money to Deposit -->", twohundred)
    print("Money to Deposit -->", onehundred)
    print("Money to Deposit -->", fifty)
    print("Money to Deposit -->", twenty)
    print("Money to Deposit -->", ten)
    print("Money to Deposit -->", five)
    print("Money to Deposit -->", one)

def cc3():
    sender = input("Sender Name --> ")
    item = input("Type of item --> ")
    isFragile = eval(input("is it fragile --> "))
    weight = float(input("Weight of the item in kg --> "))
    distance = float(input("Distance in km --> "))
    is_express = eval(input("Express --> "))
    is_international = eval(input("International --> "))

    #Calculation steps
    base_cost = (weight * 2.50) + (distance * 0.15)

    if weight <= 2 and distance <= 100 and is_express == False and is_international == False : 
        print("Shipping fee is Free")
        Total = 0

    elif is_international == True and is_express == True :
        print("International Express Product")
        Total = (base_cost * 1.40) + 50
        
    elif is_international == True and weight > 20 or is_express == True :
        print("The Product is Express or Heavy international")
        Total = (base_cost * 1.20) + 25

    elif weight > 30 or distance > 1000 :
        print("Oversized Weight")
        Total = base_cost + 30

    else :
        print("Standard Rate")
        Total = base_cost 

    print("---------------------")
    print("Name of the sender --> ", sender)
    print("Product name -->", item)
    print("Total Price --> PHP", Total)

    if isFragile == True :
        print("Product is Fragile")

    else :
        print("Product is not Fragile")

def cc4():
    for x in range(11, 1, -1):
        for y in range(1, x):
            print("*", end=" ")
        print(" ")

    for x in range(1, 6):
        for y in range(1, x):
            print(x, end=" ")
        print(x)
        
def cc5():
    size = int(input("Enter the size of the pattern --> "))
    for x in range (5):
        for y in range (5):
            if x == y or x + y == 4:
                print("*", end=' ')
            else:
                print(" ", end=' ')
        print()

def cc6():
    number = 1

    for x in range (5):
        for y in range (x + 1):
            print(number,end=' ')
            number += 1
        print()

def cc7():
    size = int(input("What is the size? --> "))

    for x in range(size):
        for y in range(size - x - 1):
            print(" ", end="")
        for z in range(2 * x + 1):
            print("*", end="")
        print()
        
    for x in range(size - 1):
        for y in range(x + 1):
            print(" ", end="")
        for z in range(2 * (size - x - 2) + 1):
            print("*", end="")
        print()
main_menu()
