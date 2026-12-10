# Q1: Shopping Bill Calculator
#
# Write a Python program that:
# 1. Takes the price of one item as input.
# 2. Takes the quantity purchased as input.
# 3. Takes the discount percentage as input.
# 4. Takes the number of people sharing the bill as input.
#
# Requirements:
# - Convert inputs into appropriate data types.
# - Calculate the subtotal.
# - Calculate the discount amount.
# - Calculate the final bill after discount.
# - Calculate the amount each person has to pay.
# - Use type() to check the data types of converted inputs.
# - Display all results with exactly 2 decimal places.
# - Handle invalid inputs if possible.
#
# Sample Input:
# Enter item price: 249.50
# Enter quantity: 4
# Enter discount percentage: 10
# Enter number of people: 2
#
# Expected Output:
# Subtotal: 998.00
# Discount: 99.80
# Final Bill: 898.20
# Amount Per Person: 449.10

price = float(input("Enter item price "))
quantity = int(input("Enter quantity "))
discount_percentage = float(input("Enter discount percentage "))
num_of_people = int(input("Enter number of people "))

print("\nInput Data Types:")
print(type(price))
print(type(quantity))
print(type(discount_percentage))
print(type(num_of_people))

print("\n----- Shopping Bill -----")
print()

subtotal = price * quantity
discount = subtotal * discount_percentage/100
final_Bill = subtotal - discount

if num_of_people > 0:
    per_person = final_Bill / num_of_people

    print(f"Subtotal: {subtotal:.2f}")
    print(f"Discount: {discount:.2f}")
    print(f"Final Bill: {final_Bill:.2f}")
    print(f"Amount Per Person: {per_person:.2f}")

else:
    print("Number of people must be greater than zero")
