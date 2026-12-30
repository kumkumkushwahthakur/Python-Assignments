from fastapi import APIRouter

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

students = [
    {"id": 1, "name": "Asha", "course": "Python"},
    {"id": 2, "name": "Rohit", "course": "SQL"},
    {"id": 3, "name": "Priya", "course": "FastAPI"}
]


@router.get("/")
def get_students():
    return students


@router.get("/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    return {"message": "Student not found"}