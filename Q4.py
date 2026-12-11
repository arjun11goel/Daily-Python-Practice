# Day 4: Multiplication Table Generator
#
# Write a Python program that takes two integers as input:
# 1. A number whose multiplication table should be generated.
# 2. The number of rows to display.
#
# Requirements:
# 1. Use range() to generate the multiplication table.
# 2. Display the table from 1 up to the given number of rows.
# 3. Also display the table in reverse order.
# 4. Use a custom step value to display only odd multipliers.
# 5. Handle zero or negative row counts.
#
# Sample Input:
# Enter a number: 7
# Enter number of rows: 10
#
# Expected Output:
#
# Multiplication Table:
# 7 x 1 = 7
# 7 x 2 = 14
# 7 x 3 = 21
# 7 x 4 = 28
# 7 x 5 = 35
# 7 x 6 = 42
# 7 x 7 = 49
# 7 x 8 = 56
# 7 x 9 = 63
# 7 x 10 = 70
#
# Reverse Multiplication Table:
# 7 x 10 = 70
# 7 x 9 = 63
# ...
# 7 x 1 = 7
#
# Odd Multipliers Only:
# 7 x 1 = 7
# 7 x 3 = 21
# 7 x 5 = 35
# 7 x 7 = 49
# 7 x 9 = 63

number = int(input("Enter a number: "))
rows = int(input("Enter number of rows: "))

if rows > 0:
    print("Multiplication Table: ")
    for i in range(1, rows+1):
        print(f"{number} * {i} = {number * i}")
    print()
    print("Reverse Multiplication Table: ")
    for j in range(rows, 0,-1):
        print(f"{number} * {j} = {number * j}")
    print()
    print("Odd Multipliers Only: ")
    for k in range(1, rows+1, 2):
        print(f"{number} * {k} = {number * k}")
else: 
    print("Number of rows must be greater than zero.")