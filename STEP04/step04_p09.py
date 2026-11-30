# Hailey Wilson
# 11/30/26
# Positive or negative
# Keeps asking for numbers and printing whether they are positive or negative until 0 is given, then prints "All done."

num = int(input("Enter a number (0 to stop): "))

while num != 0:
    if num > 0:
        print("Postitve")
    else:
        print("Negative")
    num = int(input("Enter a number (0 to stop): "))
print("All done.")