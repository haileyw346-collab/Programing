# Hailey Wilson
# 11/30/26
# Count and add until zero
# keeps asking for numbers and adding them until 0 is given, then prints the number of numbers entered and the total.

total = 0
count = 0

num = int(input("Enter a number (0 to stop): "))

while num != 0:
    count = count + 1
    total = total + num
    num = int(input("Enter a number (0 to stop): "))

print(f"You entered {count} numbers.")
print(f"The total is {total}")