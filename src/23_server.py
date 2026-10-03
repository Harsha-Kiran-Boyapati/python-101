from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from my server"}

@app.get("/about")
def about():
    return {"name": "Harsha", "town": "Anantapur"}
