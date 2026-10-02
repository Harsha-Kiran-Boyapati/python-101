import json

try:
    with open("visits.json") as file:
        visits = json.load(file)
except FileNotFoundError:
    visits = 0

visits = visits + 1
print(f"This program has run {visits} times")

with open("visits.json", "w") as file:
    json.dump(visits, file)
