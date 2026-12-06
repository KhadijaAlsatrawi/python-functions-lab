# Exercise 1: Calculate Area of a Triangle
#
# Write a function named `calculate_area_triangle` that takes the base and height of a triangle and returns the area.
# The area formula is (base * height) / 2.
#
# Examples:
# calculate_area_triangle(10, 5) should return 25.0.
# calculate_area_triangle(7, 3) should return 10.5.
#
# Define your function and call it below.

def calculate_area_triangle(base , height):
    return (base * height) / 2

print('Exercise 1:', calculate_area_triangle(10, 5))


# Exercise 3: Convert Temperature
#
# Write a function called `convert_temperature` that takes a
# temperature and a unit ('C' for Celsius, 'F' for Fahrenheit)
# and converts the temperature to the other unit.
# The formula for converting Celsius to Fahrenheit is (Celsius * 9/5) + 32.
# The formula for converting Fahrenheit to Celsius is (Fahrenheit - 32) * 5/9.
#
# Examples:
# convert_temperature(0, 'C') should return 32.0.
# convert_temperature(32, 'F') should return 0.0.
#
# Define the function and then call it below.

def convert_temperature(temp, unit):
    if unit.upper() == 'C':
        return (temp * 9/5) + 32
    elif unit.upper() == 'F':
        return (temp - 32) * 5/9


print('Exercise 3: Convert 0°C to Fahrenheit:', convert_temperature(0, 'C'))
print('Exercise 3: Convert 32°F to Celsius:', convert_temperature(32, 'F'))


# Exercise 4: Sum to N
#
# Write a function named `sum_to` that takes a single integer n and returns the sum of all integers from 1 to n.
#
# Examples:
# sum_to(6) should return 21.
# sum_to(10) should return 55.
#
# Define the function and then call it below.

def sum_to(n):
    sum_num = 0
    for i in range(n+1):
        sum_num += i
    return sum_num

print('Exercise 4:', sum_to(6))


# Exercise 5: Find the Largest Number
#
# Write a function named `largest` that takes three integers as arguments and returns the largest of them.
#
# Examples:
# largest(1, 2, 3) should return 3.
# largest(10, 4, 2) should return 10.
#
# Define your function and test it with different inputs.

def largest(num_1, num_2, num_3):
    if num_1 > num_2:
        if num_1 > num_3:
            return num_1
        else: return num_3
    else :
        if num_2 > num_3: 
            return num_2
        else: return num_3

    

print('Exercise 5:', largest(1, 2, 3))


# Exercise 6: Calculate a Tip
#
# Create a function called `calculate_tip`. It should take the bill amount and the tip percentage (as a whole number).
# The function should return the amount of the tip.
#
# Examples:
# calculate_tip(50, 20) should return 10.
#
# Write your function and test its output below.

def calculate_tip(bill_amount, tip_percentage):
    return bill_amount * (tip_percentage / 100)

print('Exercise 6:', calculate_tip(50, 20))


# Exercise 7: Calculate Product of Numbers
#
# Write a function named `product` that takes an arbitrary number of numbers, multiplies them, and returns the product.
# Review your notes on *args for handling an arbitrary number of arguments.
#
# Examples:
# product(-1, 4) should return -4.
# product(2, 5, 5) should return 50.
#
# Define the function and call it with different sets of numbers to test.

def product(*args):
    multiplied_num = 1
    for num in args:
        multiplied_num *= num
    return multiplied_num

print('Exercise 7:', product(2, 5, 5))


# Exercise 8: Basic Calculator
#
# Create a function named `basic_calculator` that takes three arguments: 
# two numbers and a string representing an operation ('add', 'subtract', 'multiply', 'divide'). 
# Perform the provided operation on the two numbers. In operations where the order of numbers is important, 
# treat the first parameter as the first operand and the second parameter as the second operand.
#
# Examples:
# basic_calculator(10, 5, 'subtract') should return 5.
# basic_calculator(10, 5, 'add') should return 15.
# basic_calculator(10, 5, 'multiply') should return 50.
# basic_calculator(10, 5, 'divide') should return 2.
#
# Define the function and then call it below.

def basic_calculator(num_1, num_2, operation):
    if operation == 'add':
        return num_1 + num_2
    elif operation == 'subtract':
        return num_1 - num_2
    elif operation == 'multiply':
        return num_1 * num_2
    elif operation == 'divide':
        return num_1 / num_2
    else:  return "Error!"


print('Exercise 8 Result:', basic_calculator(10, 5, "subtract"))