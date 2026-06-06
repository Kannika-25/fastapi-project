from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class student(BaseModel):
    name: str
    age: int
    gender: str
    department: str
    mark: int
    email: str
    phone: str
students = [
{"name": "john", "age": 20, "gender": "male", "department": "computer science", "mark": 85, "email": "john@gmail.com", "phone": "7010947373"},
{"name": "sneha", "age": 22, "gender": "female", "department": "electronics", "mark": 90, "email": "sneha@gmail.com", "phone": "9876543210"},
{"name": "arjun", "age": 21, "gender": "male", "department": "mechanical", "mark": 80, "email": "arjun@gmail.com", "phone": "9876703211"},
{"name": "priya", "age": 19, "gender": "female", "department": "civil", "mark": 88, "email": "priya@gmail.com", "phone": "9876953212"},
{"name": "rohit", "age": 23, "gender": "male", "department": "biotechnology", "mark": 82, "email": "rohit@gmail.com", "phone": "8765953213"},
{"name": "ananya", "age": 20, "gender": "female", "department": "computer science", "mark": 87, "email": "ananya@gmail.com", "phone": "9885353214"},
{"name": "vikram", "age": 22, "gender": "male", "department": "electronics", "mark": 91, "email": "vikram@gmail.com", "phone": "9643753215"},
{"name": "neha", "age": 21, "gender": "female", "department": "civil", "mark": 88, "email": "neha@gmail.com", "phone": "9876954873"},
{"name": "sahil", "age": 19, "gender": "male", "department": "mechanical", "mark": 80, "email": "sahil@gmail.com", "phone": "9645743216"},
{"name": "isha", "age": 23, "gender": "female", "department": "biotechnology", "mark": 85, "email": "isha@gmail.com", "phone": "9807523217"},
]
@app.get("/")
def home():
    return {"message": "Student CRUD API Working"}
@app.get("/students")
def get_students():
    return students
@app.get("/students/{name}")
def get_student(name: str):
    found_student = next(
        (s for s in students if s["name"] == name),
        None
    )
    if found_student:
        return found_student
    return {"message": "Student not found"}
@app.post("/students")
def add_student(new_student: student):
    students.append(new_student.dict())
    return {
        "message": "Student added successfully",
        "student": new_student
    }
@app.put("/students/{name}")
def update_student(name: str, updated_student: student):
    for student in students:
        if student["name"] == name:
            student["age"] = updated_student.age
            student["gender"] = updated_student.gender
            student["department"] = updated_student.department
            student["mark"] = updated_student.mark
            student["email"] = updated_student.email
            student["phone"] = updated_student.phone
            return {
                "message": "Student updated successfully",
                "student": student
            }
    return {"message": "Student not found"}
@app.delete("/students/{name}")
def delete_student(name: str):
    for student in students:
        if student["name"] == name:
            students.remove(student)
            return {
                "message": "Student deleted successfully"
            }
    return {"message": "Student not found"}