# Q2: Number Analyzer
#
# Write a Python program that takes two integers as input
# and performs the following operations:
#
# 1. Calculate their sum, difference, product and division.
# 2. Calculate the remainder and floor division.
# 3. Calculate the first number raised to the power of the second.
# 4. Check whether the first number is greater than, less than,
#    or equal to the second number.
# 5. Check whether both numbers are even.
# 6. Check whether at least one number is negative.
# 7. Check whether both numbers are positive and non-zero.
# 8. Check whether the first number is divisible by the second.
#
# Requirements:
# - Use appropriate arithmetic operators.
# - Use comparison operators.
# - Use logical operators (and, or, not).
# - Use the modulo operator where required.
# - Display results using readable f-strings.
# - Handle division by zero.
#
# Sample Input:
# Enter first number: 12
# Enter second number: 5
#
# Expected Output:
# Sum: 17
# Difference: 7
# Product: 60
# Division: 2.4
# Remainder: 2
# Floor Division: 2
# Power: 248832
# First number is greater: True
# Both numbers are even: False
# At least one number is negative: False
# Both numbers are positive: True
# First number is divisible by second: False

first = int(input("Enter first number: "))
second = int(input("Enter second number: "))

if second != 0:
    add = first + second
    difference = first - second
    product = first * second
    division = first / second
    remainder = first % second
    floor_division = first // second
    power = first ** second

    print()
    print(f"Sum: {add}")
    print(f"Difference: {difference}")
    print(f"Product: {product}")
    print(f"Division: {division:.2f}")
    print(f"Remainder: {remainder}")
    print(f"Floor Division: {floor_division}")
    print(f"Power: {power}")

    print(f"First number is greater than second: {first > second}")
    print(f"First number is lesser than second: {first < second}")
    print(f"First number is equal to the second: {first == second}")
    print(f"First number is not equal to second: {not first == second}")
    print(f"Both numbers are even: {first%2 == 0 and second%2 == 0}")
    print(f"At least one number is negative: {first<0 or second<0}")
    print(f"Both numbers are positive: {first>0 and second>0}")
    print(f"First number is divisible by second: {first%second == 0}")
else:
    print("Second Number must be not zero")