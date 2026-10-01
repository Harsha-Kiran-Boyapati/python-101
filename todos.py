import requests

number = input("Todo number: ")
response = requests.get(f"https://jsonplaceholder.typicode.com/todos/{number}")

if response.status_code == 200:
    todo = response.json()
    print(todo["title"])
else:
    print("Not found")
