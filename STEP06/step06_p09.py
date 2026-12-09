# Hailey Wilson
# 12/9/26
# Lowest and which day

temps = [61, 58, 67, 72, 64, 59, 70]

lowest = [temps[0], 1]

for i in range(1, len(temps)):
    if temps[i] < lowest[0]:
        lowest[0] = temps[i]
        lowest[1] = i + 1

print(f"Lowest: {lowest[0]} on day {lowest[1]}")