# Hailey Wilson
# 11/30/26
# Average of five test scores
# asks for 5 test scores then prints the average rounded to one decimal place.

total = 0

for count in range(5):
    score = int(input("Test score: "))
    total = total + score

average = total / 5

print(f"Average: {average:.1f}")