# Hailey Wilson
# 12/3/26
# Average of three
# 

def average_of_three(a, b, c):
    return (a+b+c)/3

scoreA = int(input("Score 1: "))
scoreB = int(input("Score 2: "))
scoreC = int(input("Score 3: "))
print(f"Average: {average_of_three(scoreA, scoreB, scoreC):.1f}")