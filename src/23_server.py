from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from my server"}

@app.get("/about")
def about():
    return {"name": "Harsha", "town": "Anantapur"}

@app.get("/hello/{name}")
def hello(name):
    return {"message": f"Hello, {name}!"}

@app.get("/square/{number}")
def square(number: int):
    return {"number": number, "square": number * number}
