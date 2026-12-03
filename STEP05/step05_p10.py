# Hailey Wilson
# 12/3/26
# Temperature table
# 

def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

print("Celsius  Fahrenheit")
for num in range(0, 101, 20):
    print(f"{num:<9}{to_fahrenheit(num)}")