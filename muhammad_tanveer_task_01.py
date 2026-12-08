
# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 01: Variables, Data Types, Input, Operators & Typecasting
# ============================================================
#
#  Name            : Muhammad Tanveer
#  GitHub username : libra-mtanveer316
#  Date            : 28 November 2026
#
#  (File name: muhammad_tanveer_task_01.py)
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES
# ############################################################

# The exercise questions are in the Session 01 recording.
# Watch the video, note down Exercises 1, 2 and 3, and solve
# them here.
#
# Session 01 recording (YouTube playlist):
# https://youtube.com/playlist?list=PLOMPeCDSq-kc&si=uY9I27bFj8yUqc00


# ------------------------------------------------------------
# Exercise 1
# ------------------------------------------------------------

print(7/2)       # Output: 3.5, divides 7 by 2
print(7//2)      # Output: 3, floor division removes the decimal part
print("7" + "2") # Output: 72, joins the two strings
print(type(7.0)) # Output: <class 'float'>
print(2 + 3 * 4 ** 2) # Output: 50, follows operator precedence
print(bool("0")) # Output: True, a non-empty string is truthy


# ------------------------------------------------------------
# Exercise 2
# ------------------------------------------------------------

# The original code had a TypeError because input() returns a string.
Name = input("Name: ")
print("Name:", Name)

age = int(input("Age: ")) # Convert the input to an integer for calculation.
print("Next Year:", age + 1)
print("Done")


# ------------------------------------------------------------
# Exercise 3
# ------------------------------------------------------------

TotalBill = int(input("Input the total bill (in rupees): "))
NoOfFriends = int(input("How many friends are paying: "))

print("======Bill Distributor======")
print("Total bill:", TotalBill)
print("Numbers of friends:", NoOfFriends)
print("Each pays:", TotalBill // NoOfFriends)
print("Left over:", TotalBill % NoOfFriends)


# ############################################################
#  PART B: TASKS
# ############################################################


# ------------------------------------------------------------
# Task 1: Variables and Data Types
# ------------------------------------------------------------

# Store values in variables using different data types:
# string, integer, float and boolean.
Name = "Muhammad Tanveer"
Age = 17
height = 5.7
isStudent = True

# The type() function tells us the data type of each value.
print(Name, type(Name))
print(Age, type(Age))
print(height, type(height))
print(isStudent, type(isStudent))


# ------------------------------------------------------------
# Task 2: Temperature Converter (Input and Typecasting)
# ------------------------------------------------------------

tempCel = float(input("Enter temperature in Celsius: "))

tempFah = (tempCel * 9 / 5) + 32
tempKel = tempCel + 273.15

print("Fahrenheit:", tempFah)
print("Kelvin:", tempKel)


# ------------------------------------------------------------
# Task 3: Simple Calculator (Arithmetic Operators)
# ------------------------------------------------------------

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)
print("Floor division:", num1 // num2)
print("Modulus:", num1 % num2)
print("Power:", num1 ** num2)


# ------------------------------------------------------------
# Task 4: Savings Tracker (Assignment Operators)
# ------------------------------------------------------------

saving = 1000
print("Starting savings:", saving)

saving += 500
print("After gift:", saving)

saving -= 300
print("After buying books:", saving)

saving *= 2
print("After doubling:", saving)


# ------------------------------------------------------------
# Task 5: Scholarship Check (Comparison and Logical Operators)
# ------------------------------------------------------------

marks = int(input("Enter your marks: "))
attendance = int(input("Enter your attendance percentage: "))

marks_check = marks >= 80
attendance_check = attendance >= 75
qualifies = marks_check and attendance_check

print("Marks 80 or more:", marks_check)
print("Attendance 75% or more:", attendance_check)
print("Qualifies for scholarship:", qualifies)


# ############################################################
#  BEFORE YOU SUBMIT
# ############################################################
# [ ] Your name is written at the top of this file.
# [ ] The file is saved as muhammad_tanveer_task_01.py.
# [ ] The whole file runs without errors.
# [ ] Your output matches the examples.
# ############################################################
