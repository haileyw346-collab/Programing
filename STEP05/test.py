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

def area_print(width, length):
    print(width * length)

def area_return(width, length):
    return width * length

def calculate_tip(bill, percent):
    """
    Purpose: work out the tip on a resturant bill
    Parameters: bill (float) - the bill amount
                Percent (int) - the tip percent, example 20
    Returns the tip amount (float)
    """
    return bill * percent / 100

def letter_grade(score):
    """
    Purpose: turn a number score into a letter grade.
    Parameters: score(int) - the score from 0 to 100
    Returns: the letter grade
    """
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def calculate_total(price, quantity):
    """
    
    """
    return price * quantity

def main():
    """
    Purpose: run the program.
    """
    # Input
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    # Processing
    total = calculate_total(price, quantity)
    # Output
    print(f"Total: ${total:.2f}")

# Start the program
if __name__ == "__main__":
    main()





