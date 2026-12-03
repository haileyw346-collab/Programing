# Hailey Wilson
# 12/3/26
# Bigger of two
# 

def bigger(a, b):
    if a > b:
        return a
    else:
        return b

numA = int(input("First number: "))
numB = int(input("Seccond number: "))
print(f"The bigger number is {bigger(numA, numB)}")