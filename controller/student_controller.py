from fastapi import APIRouter,status


from schema import StudentCreate, StudentUpdata
from service.student_service import StudentService

router = APIRouter(prefix="/student", tags=["Student"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def add_student(student:StudentCreate):
    service=StudentService()
    return service.save_student(student)

@router.get("/", status_code=status.HTTP_200_OK)
def get_all_students():
    service=StudentService()
    return service.get_all_students()

@router.delete("/{student_id}", status_code=status.HTTP_200_OK)
def delete_student(student_id:int):
    service=StudentService()
    return service.delete_student(student_id)

@router.patch("/{student_id}", status_code=status.HTTP_200_OK)
def update_student(student_id:int , student:StudentUpdata):
    service=StudentService()
    return service.update_student(student_id,student)

@router.get("/{student_id}", status_code=status.HTTP_200_OK)
def get_student_by_id(student_id:int):
     service=StudentService()
     return service.get_student_by_id(student_id)



