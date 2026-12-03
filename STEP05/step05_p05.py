# Hailey Wilson
# 12/3/26
# Even or odd
# 

def is_even(num):
    return num % 2 == 0

num = int(input("Enter a number: "))
if is_even(num):
    print(f"{num} is even.")
else:
    print(f"{num} is odd.")