# Hailey Wilson
# 12/3/26
# Use main()
# 

def calculate_total(price, quantity):
    return price*quantity

def main():
    item = input("Item: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    print(f"{quantity} {item} cost ${calculate_total(price, quantity):.2f}")


if __name__ == "__main__":
    main()