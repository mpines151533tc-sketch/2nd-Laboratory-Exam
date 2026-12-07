# Task 4: Conditions (25 points)
#
# Discount rules for the canteen:
#     student            -> 10% off the subtotal
#     senior or pwd      -> 20% off the subtotal
#     any other customer -> no percentage discount
# Extra rule: if the subtotal is 500 or more, take an additional 25 pesos off.
# Both rules can apply together (for example a student with a 600 peso order).
#
# The customer type may be typed in any capitalisation and with extra spaces,
# so " SENIOR " counts as senior.
#
# The first three lines read the input for you. Do not change them.
# Print exactly three lines. Example, if the input is student, 200 and 300:
#     Discount: 20.00
#     Payable: 180.00
#     Payment OK
#
# Rules:
#   Discount = percentage discount + the extra 25 if it applies, rounded to 2 decimals
#   Payable  = subtotal - discount, rounded to 2 decimals
#   Last line is "Payment OK" if the payment covers the payable amount
#   (paying the exact amount is OK), otherwise "Insufficient payment".
#
# RULE: never put text inside input(). The grader types the answers for you.

customer_type = input()
subtotal = float(input())
payment = float(input())

# TODO: write your code below
customer_type = input()
subtotal = float(input())
payment = float(input())

# Clean the customer_type input by removing spaces and converting to lowercase
cleaned_type = customer_type.strip().lower()

# Determine percentage discount
if cleaned_type == "student":
    discount = subtotal * 0.10
elif cleaned_type == "senior" or cleaned_type == "pwd":
    discount = subtotal * 0.20
else:
    discount = 0.0

# Apply extra 25 pesos discount if subtotal is 500 or more
if subtotal >= 500:
    discount += 25.0

# Calculate final payable amount
payable = subtotal - discount

# Print the discount and payable rounded to 2 decimal places
print(f"Discount: {discount:.2f}")
print(f"Payable: {payable:.2f}")

# Check if payment is enough (using round to avoid floating-point precision issues)
if round(payment, 2) >= round(payable, 2):
    print("Payment OK")
else:
    print("Insufficient payment")

