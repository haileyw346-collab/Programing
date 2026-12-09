# Hailey Wilson
# 12/9/26
# Team list from input

team = []

for count in range(3):
    name = input("Player name: ")
    team.append(name)

print(f"Team: {", ".join(team)}")