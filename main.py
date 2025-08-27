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
"""x = float(input("Enter the first side: "))
y = float(input("Enter the second side: "))
z = float(input("Enter the third side: "))

# if all sides are equal print equilateral
if x == y and y == z:
    print("The triangle is equilateral")
elif x==y or y == z or x==z:
    print("not equal")
elif x != y and y!= z:
    print("Triangle is Scalene")
"""


# For loop
"""
file = open("tasks.txt","r")
tasks = (file.read().split("\n"))

for task in tasks:
    print(f"{tasks.index(task)}. {task}")
"""

# use loop to calculate the sum of the numbers below

"""numbers =[10,5,20,8,15]
total = 0

for n in numbers:
    total +=n
    print(total)"""

# open email file
"""email_file = open("emails.txt", "r")
emails = email_file.read().split("\n")
print(emails)
# names = []

for email in emails:
    name = email.split('@')[0]  
    print(name)
    # names.append(name)
    # print(name)
# print(names)"""

# Functions
# function to register user
"""def register_user(name, email, password):
    # check if user does not already exist
    # Hash user password
    # validate inputs
    # check if user is not a robot
    # return response
    # print("Ama is a girl")
    return "User registered successfully!"

# calling the register user funtion
response = register_user("Ama", "eliza@example.com",12345)
print(response)"""

# define a function to add a task
"""def add_task():
    # save the task to a databse
    task = input("what tasks do you want to perform today: ")
    # returnd response
    return task"""

# function to output tasks
"""def show_task():
    # get all tasks from database
    tasks = []
    task = input("Enter your task: ")
    tasks.append(task)
    print(tasks)
    return tasks

show_task()"""

# funtion to edit task
"""
import add
import show
import update
import delete

add_task_response = add.add_task("sleep")
print(add_task_response)

show_tasks_response = show.show_task()
print(show_tasks_response)

update_task_response = update.update_task("sleep", "wake up")
print(update_task_response)

delete_task_response = delete.delete_task("wake up")
print(delete_task_response)"""

# Importing modules

import tkinter as tk
import ui


app = tk.Tk()
# title
app.title("Task Manager")
app.geometry("720x480")

ui.show_all_tasks_frame(app)

app.mainloop()