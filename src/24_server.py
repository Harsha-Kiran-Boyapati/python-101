from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    marks: int

@app.post("/students")
def add_student(student: Student):
    return {"message": f"Welcome, {student.name}!", "marks": student.marks}
