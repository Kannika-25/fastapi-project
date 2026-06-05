from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class user(BaseModel):
    name: str
    age: int
@app.get("/")
def home():
    return {"message": "Hello World"}
@app.get("/about")
def about():
    return {"project": "Learning FastAPI"}
@app.get("/about")
def about():
    return {"info": "This is about page"}
@app.get("/user/{name}")
def get_user(name: str):
    return {"username": name}
@app.get("/search")
def search(name: str):
    return {"search": name}
@app.post("/create-user")
def create_user(user: user):
    return {
        "name": user.name,
        "age": user.age
    }
@app.put("/update-user")
def update_user(user: user):
    return {
        "message": "User updated successfully",
        "updated_data": user    
    }
@app.delete("/delete-user/{name}")
def delete_user(name: str):
    return {"message": f"{name} deleted successfully"}
