import requests

student = {"name": "Ravi", "marks": 72}
response = requests.post("http://127.0.0.1:8000/students", json=student)
print(response.status_code)
print(response.json())
