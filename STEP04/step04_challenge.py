# Hailey Wilson
# 11/30/26
# Class Score Summary
"""
Asks for the number of students in a class, checks if it is within range and asks again until it is.
Then asks for each student's score, makes sure each score is between 0 and 100, and asks again if the score is not.
Then checks if the score is passing and adds it to a total.
If at least one student is passing, adds one "#" to the variable chart for each passing student, and sets it to "none" if no students are passing.
prints a Class summary with the number of students, the average score (the total score / the number of students), how many students are passing, and the chart.
"""

# Named constatnts
PASSING_SCORE = 70

passing = 0
total = 0
chart = ""

# input
students = int(input("How many students? (1-30): "))
while students < 1 or students > 30:
    print("Please enter 1 to 30.")
    students = int(input("How many students? (1-30): "))

for num in range(1, students + 1):
    score = int(input(f"Score for student {num}: "))
    while score < 0 or score > 100:
        print("Scores must be 0 to 100.")
        score = int(input(f"Score for student {num}: "))
#processing
    if score > PASSING_SCORE:
        passing = passing + 1
    total = total + score

if passing != 0:
    for count in range(passing):
        chart = chart + "#"
else:
    chart = "none"

# output
print("\n--- Class Summary ---")
print(f"Students:  {students}")
print(f"Average:   {(total / students):.1f}")
print(f"Passing:   {passing}")
print(f"Chart:     {chart}")