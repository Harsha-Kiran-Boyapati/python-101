import random

def roll(sides):
    return random.randint(1, sides)

sides = int(input("How many sides? "))
count = int(input("How many dice? "))

rolls = []
for i in range(count):
    rolls.append(roll(sides))

counts = {}
for r in rolls:
    counts[r] = counts.get(r, 0) + 1

print("Rolls:", rolls)
print("Total:", sum(rolls))
print("Different faces:", len(set(rolls)))
for face in range(1, sides + 1):
    print(face, "came up", counts.get(face, 0), "times")
