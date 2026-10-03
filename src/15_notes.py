note = input("Write a note: ")
with open("../data/my_notes.txt", "a") as file:
    file.write(note + "\n")

print("All notes:")
with open("../data/my_notes.txt") as file:
    for line in file:
        print(line.strip())
