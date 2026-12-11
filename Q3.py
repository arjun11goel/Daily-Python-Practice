# Day 3: Student Result and Grade Calculator
#
# Write a Python program that takes the following inputs:
# 1. Student name
# 2. Marks in three subjects (out of 100)
# 3. Attendance percentage (out of 100)
#
# Requirements:
#
# 1. Check whether all inputs are valid.
#    - Marks must be between 0 and 100.
#    - Attendance must be between 0 and 100.
#    - Student name must not be empty.
#
# 2. Calculate the total marks and average percentage.
#
# 3. Determine the result:
#    - If the student scores below 35 in ANY subject,
#      the result is "Fail".
#    - Otherwise, if attendance is below 75%,
#      the result is "Not Eligible".
#    - Otherwise, the student passes.
#
# 4. Determine the grade for students who pass:
#    - Average >= 90: Grade A
#    - Average >= 75: Grade B
#    - Average >= 60: Grade C
#    - Average >= 45: Grade D
#    - Otherwise: Grade E
#
# 5. Use:
#    - if, elif and else
#    - Nested conditions
#    - and, or and not
#    - Truthiness checks
#    - Short-circuit evaluation
#
# Sample Input:
# Enter student name: Rahul
# Enter marks in subject 1: 85
# Enter marks in subject 2: 90
# Enter marks in subject 3: 80
# Enter attendance percentage: 85
#
# Expected Output:
# Student Name: Rahul
# Total Marks: 255
# Average: 85.00%
# Result: Pass
# Grade: B
#
# Try different inputs to test invalid marks, low attendance,
# failing marks, and empty student names.

name = input("Enter student name: ")
marks1 = int(input("Enter marks in subject 1: "))
marks2 = int(input("Enter marks in subject 2: "))
marks3 = int(input("Enter marks in subject 3: "))
attendance = int(input("Enter attendance percentage: "))

if name.strip() and 0<=marks1<=100 and 0<=marks2<=100 and 0<=marks3<=100 and 0<=attendance<=100:
    total_marks = marks1 + marks2 + marks3
    average_percentage = (total_marks)/3
    print(f"Total Marks: {total_marks}")
    print(f"Average: {average_percentage:.2f}%")

    if marks1<35 or marks2<35 or marks3<35:
        print("Result: Fail")
    elif attendance < 75:
        print("Result: Not Eligible")
    else:
        print("Result: Pass")
        if average_percentage>=90:
            print("Grade: A")
        elif average_percentage>=75:
            print("Grade: B")
        elif average_percentage>=60:
            print("Grade: C")
        elif average_percentage>=45:
            print("Grade: D")
        else:
            print("Grade: E")
else:
    print("")
    print("Marks must be between 0 and 100")
    print("Attendance must be between 0 and 100.")
    print("Student name must not be empty.")
