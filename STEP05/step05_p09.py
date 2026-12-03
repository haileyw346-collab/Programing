# Hailey Wilson
# 12/3/26
# Rectangle area and perimeter
# 

def calculate_area(width, height):
    return width * height

def calculate_perimeter(width, height):
    return 2 * width + 2 * height

width = float(input("Width: "))
height = float(input("Height: "))
print(f"Area:      {calculate_area(width, height)}")
print(f"Perimeter: {calculate_perimeter(width, height)}")