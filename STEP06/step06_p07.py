# Hailey Wilson
# 12/9/26
# Count the passing scores

scores = [88, 64, 92, 71, 55, 79, 100]

passing = 0

for score in scores:
    if score >= 70:
        passing = passing + 1

print(f"{passing} of {len(scores)} are passing.")