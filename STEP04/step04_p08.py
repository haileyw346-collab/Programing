# Hailey Wilson
# 11/30/26
# Countdown
# Asks for a number to count down from, then uses a for loop to count down from that number before printing "Liftoff!"

count = int(input("Count down from: "))

for num in range(count, 0, -1):
    print(num)

print("Liftoff!")