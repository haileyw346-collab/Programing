# Hailey Wilson
# 11/30/26
# Ask again until it is in range
# Asks for a rating and checks if it is in range. If it is out of range, it asks again.

rating = int(input("Rate the movie (1-10): "))

while rating < 1 or rating > 10:
    print("Please enter 1 to 10.")
    rating = int(input("Rate the movie (1-10): "))

print(f"Your rating: {rating}")