# (ctrl+/ is used for commenting)
# Request user to input their name
"""name = input("What is your name?: ")
print(name)
# Print welcome message with user's name
#print("Welcome, " + name + " to GROW cohort 6 bootcamp at Buro.")

# String Formatting
print(f"Welcome, {name} to GROW cohort 6 bootcamp at Buro.")"""



# Simple Calculator
"""
# Ask user to enter first number
first_number = int(input("Enter first number: "))
# Ask user to enter second number
second_number = int(input("Enter second number: "))
# Add the two numbers
result = first_number + second_number
# print the result
print(f'The sum of the two numbers is {result}')
"""

# Python Fullname to Uppercase
# Ask user to enter their first name
# first_name = input("Enter your first name: ")
# Ask user to enter their last name
# last_name = input("Enter your last name: ")
# print user's fullname in uppercase'
# print(f"{first_name.upper()} {last_name.upper()}")

# Conditional statement
"""age = int(input("How old are you?: "))
if age >= 18 and age <= 45:
    print("You have access.")
else:
    print("You are not allowed here")"""

"""# Ask user to input an integer
number = int(input("Enter a whole number: "))
# Determine the modulo of the integer
if number % 2 == 0:
    print(f"{number} is an Even number")
else:
    print(f"{number} is an Odd number")

            # OR

# Ask user to input an integer
num = int(input("Enter a whole number: "))
# Find the integer modulo 2
num_modulo = num % 2
# If the remainder is equal to 0 print Even
if num_modulo == 0:
    print(f"{num} is an Even number")
# Else print odd
else:
    print(f"{num} is an Odd number")"""

# Grading System
"""# Ask user to input their mark as a number
mark = int(input("Enter the marks here: "))
# If the score is between 90 to 100(inclusive) print grade A
if mark >=90 and mark:
    print(f"{mark} is Grade A")
# If the score is between 80 to 89(inclusive) print grade B
if mark >=80 and mark <= 89:
    print(f"{mark} is Grade B")
# If the score is between 70 to 79(inclusive) print grade C
if mark >= 70 and mark <= 79:
    print(f"{mark} is Grade C")
# If the score is between 60 to 69(inclusive) print grade D
if mark >=60 and mark <= 69:
    print(f"{mark} is Grade D")
# If the score is between 0 to 59(inclusive) print grade F
if mark >=0 and mark <= 59:
    print(f"{mark} is Grade F")
"""

# DISCOUNT SYSTEM
"""actual_price = float(input("Enter price of the item: "))
if actual_price >= 100:
    discount_1= (20/100)*(actual_price)
    discount_price1 = actual_price - discount_1
    print(f"There is a 20% discount. So instead of paying {actual_price}, you will pay Gh{discount_price1}")
elif actual_price >= 50:
    discount_2= 10/100 *(actual_price)
    discount_price2 = actual_price - discount_2
    print(f"There is a 20% discount. So instead of paying {actual_price}, you will pay Gh{discount_price2}") 
else:
    print(f"since your total purchase is less than 50, you do not have any discount. you are to pay Gh{actual_price}")"""

# Calculate the average of two numbers
# take two numbers as input
"""num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
# declare the average variable
average = (num1 + num2) / 2
# display the average
print(f"the aversge of the two numbers is {average}")

# accept an age input from the user
name = input("Enter your fullname: ")
age = int(input("Enter your age: "))
# if the age is less than 18 and the average is equal to 20,
# print{name}, you are not allowed to vote
if (age < 18) and (int(average == 20)):
    print(f"{name} you are not allowed to vote")
elif (age >= 18) and (int(average >= 20)):
    print(f"{name}, you are allowed to vote")
elif (age >= 18) or (average == 10):
    print(f"{name}, you are allowed to vote")"""

# Triangle
# Ask user to input the length of the 3 sides of a triangle
x = float(input("Enter the first side: "))
y = float(input("Enter the second side: "))
z = float(input("Enter the third side: "))

# if all sides are equal print equilateral
if x == y and y == z:
    print("The triangle is equilateral")
elif x==y or y == z or x==z:
    print("not equal")
elif x != y and y!= z:
    print("Triangle is Scalene")