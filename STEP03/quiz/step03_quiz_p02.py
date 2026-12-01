# Hailey Wilson
# 12/1/26
# Ticket price

age = int(input("Age: "))
price = 0

if age < 12:
    price = 5
elif age >= 65:
    price = 6
else:
    price = 10

print(f"Ticket price: ${price}")


"""
Test run:
Age: 65
Ticket price: $6
"""