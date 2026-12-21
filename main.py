from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class student(BaseModel):
    id : int 
    name : str 
    grade : int

students = [student(id=1,name="ali",grade=41),
            student(id=2,name="maryam",grade=30)]

@app.get("/students/")
def read_student():
    return students

@app.post("/students/")
def create_student(new_student:student):
    students.append(new_student)
    return new_student
    
@app.put("/students/{student_id}")
def update_student(student_id:int,update_student:student):
    for index , student in enumerate(students):
        if student.id == student_id:
            students[index] = update_student
            return update_student
    return{"error":"student not found"}


@app.delete("/students/{student_id}")
def delete_stud(student_id):
    for index , student in enumerate(students):
        if student.id == student_id:
            del students[index]
            return {"message":"student deleted"}
    return {"error":"student not found"}