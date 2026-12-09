# Hailey Wilson
# 12/9/26
# Daily Steps Tracker

# named constants
GOAL = 10000

def main():
# Input

    steps = []
    days = int(input("How many days? (1-7): "))
    while days > 7 or days < 1 :
        print("Please enter 1 to 7.")
        days = int(input("How many days? (1-7): "))
    for count in range(1, days + 1):
        steps.append(int(input(f"Steps on day {count}: ")))

# Processing

    total = 0
    best = [steps[0], 1]
    goal = 0

    for i in range(len(steps)):
        total = total + steps[i]
        if steps[i] > best[0]:
            best[0] = steps[i]
            best[1] = i + 1
        if steps[i] >= GOAL:
            goal = goal + 1
    average = total/len(steps)

# Output

    print("\n--- Step Report ---")
    print(f"Total Steps:   {total}")
    print(f"Average:       {average:.1f}")
    print(f"Best day:      day {best[1]} ({best[0]} steps)")
    print(f"Goal reached:  {goal} of {len(steps)} days")
    print(f"Sorted:        {sorted(steps)}")





if __name__ == "__main__":
    main()