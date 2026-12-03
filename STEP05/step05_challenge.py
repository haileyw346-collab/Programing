# Hailey Wilson
# 12/3/26
# Pizza order
# 

PIZZA_PRICE = 11.99
TAX_RATE = 0.0675

def get_pizza_count():
    count = int(input("How many pizzas? (1-10): "))
    while count < 1 or count > 10:
        print("Please enter 1 to 10.")
        count = int(input("How many pizzas? (1-10): "))
    return count

def calculate_subtotal(pizzas):
    return pizzas * PIZZA_PRICE

def calculate_tax(subtotal):
    return subtotal * TAX_RATE

def print_receipt(name, pizzas, subtotal, tax):
    print(f"--- Order for {name} ---")
    print(f"Pizzas:    {pizzas}")
    print(f"Subtotal:  ${subtotal:.2f}")
    print(f"Tax:       ${tax:.2f}")
    print(f"Total:     ${(subtotal+tax):.2f}")

def main():
    name = input("Name for the order: ")
    pizzas = get_pizza_count()
    subtotal = calculate_subtotal(pizzas)
    tax = calculate_tax(subtotal)
    print("")
    print_receipt(name, pizzas, subtotal, tax)

if __name__ == "__main__":
    main()
