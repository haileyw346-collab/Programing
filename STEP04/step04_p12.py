# Hailey Wilson
# 11/30/26
# Star bar
# asks for a player's name and points, then uses a for loop to make a bar with one "*" per point.

bar = ""

name = input("Player name: ")
points = int(input("Points scored: "))

for num in range(points):
    bar = bar + "*"

print(f"{name}: {bar}")