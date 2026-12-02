def print_welcome():
    print("Welcome to MCCC!!")
    print("-" * 30)

def greet(name):
    print(f"Hello, {name}!")

def print_score(name, score):
    print(f"{name} scored {score}")

def add_tax(price):
    total = price * 1.07
    return total

def double(number):
    return number * 2

print(double(4) + double(10))