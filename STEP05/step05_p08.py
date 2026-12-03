# Hailey Wilson
# 12/3/26
# A line of ant length
# 

def print_line(symbol, length):
    line = ""
    for num in range (0, length):
        line = line + symbol
    print(line)

print_line("*", 10)
print_line("-", 15)
print_line("#", 5)