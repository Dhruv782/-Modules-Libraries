# ==============================
# 1. Custom Math Module (Example)
# Save this as mymath.py
# ==============================

"""
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    return "Cannot divide by zero"
"""

# ==============================
# 2. Import Custom Module (Example)
# Save this as main.py
# ==============================

"""
import mymath

print("Addition:", mymath.add(10, 5))
print("Subtraction:", mymath.subtract(10, 5))
print("Multiplication:", mymath.multiply(10, 5))
print("Division:", mymath.divide(10, 5))
"""

# ==============================
# 3. String Module (Example)
# Save as string_operations.py
# ==============================

"""
def upper(text):
    return text.upper()

def lower(text):
    return text.lower()

def reverse(text):
    return text[::-1]
"""

"""
import string_operations

text = "Python"
print("Upper:", string_operations.upper(text))
print("Lower:", string_operations.lower(text))
print("Reverse:", string_operations.reverse(text))
"""

# ==============================
# 4. Random Module
# ==============================

import random

print("5 Random Integers:")
for i in range(5):
    print(random.randint(1, 100))

# ==============================
# 5. Datetime Module
# ==============================

from datetime import datetime

now = datetime.now()
print("\nCurrent Date and Time:", now)

# ==============================
# 6. Math Module (Factorial)
# ==============================

import math

num = 5
print("\nFactorial of", num, "=", math.factorial(num))

# ==============================
# 7. Package Example (shapes)
# Folder Structure:
#
# shapes/
#     __init__.py
#     circle.py
#     rectangle.py
# ==============================

"""
# circle.py
def area(radius):
    return 3.14 * radius * radius

# rectangle.py
def area(length, width):
    return length * width

# main.py
from shapes.circle import area as circle_area
from shapes.rectangle import area as rectangle_area

print("Circle Area:", circle_area(5))
print("Rectangle Area:", rectangle_area(4, 6))
"""

# ==============================
# 8. Import Multiple Functions
# ==============================

"""
from mymath import add, subtract

print("Add:", add(8, 4))
print("Subtract:", subtract(8, 4))
"""

# ==============================
# 9. Shuffle a List
# ==============================

numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print("\nShuffled List:", numbers)

# ==============================
# 10. Difference Between Two Dates
# ==============================

from datetime import date

date1 = date(2026, 7, 1)
date2 = date(2026, 7, 9)

difference = date2 - date1
print("\nDifference Between Dates:", difference.days, "days")

# ==============================
# 11. OS Module - List Files
# ==============================

import os

print("\nFiles in Current Directory:")
for file in os.listdir():
    print(file)