# Hailey Wilson
# 12/9/26
# Average with a function

def average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total/len(numbers)

quiz_scores = [10, 4, 7, 8, 7]
test_scores = [65, 66, 20, 45, 88]

print(f"Quiz average: {average(quiz_scores):.1f}")
print(f"Test average: {average(test_scores):.1f}")