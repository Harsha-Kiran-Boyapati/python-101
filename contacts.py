import json

try:
    with open("contacts.json") as file:
        contacts = json.load(file)
except FileNotFoundError:
    contacts = []

name = input("Name: ")
town = input("Town: ")
contacts.append({"name": name, "town": town})

with open("contacts.json", "w") as file:
    json.dump(contacts, file)

print(f"{len(contacts)} contacts saved:")
for contact in contacts:
    print(contact["name"], "from", contact["town"])
