from repository import student_repository
from schema import StudentCreate, StudentResponse, StudentUpdata
from model.student_model import Student
from pydantic import BaseModel

class StudentService:
    def __init__(self):
        self.repository= student_repository.Student_Repository()


    def save_student(self,student_payload:StudentCreate):
        model=Student(**student_payload.model_dump())
        db_response=self.repository.add_student(model)
        return StudentResponse.model_validate(db_response)

    def get_all_students(self):
        student_list=self.repository.get_all_students()
        response_list=[]
        for student in student_list:
            response_list.append(StudentResponse.model_validate(student))

        return response_list

    def delete_student(self,student_id):
        return self.repository.delele_student(student_id)

    def update_student(self,student_id:int,student_payload:StudentUpdata):
        payload=student_payload.model_dump(exclude_unset=True,exclude_none=True)
        db_object=self.repository.update_student(student_id,payload)
        return StudentResponse.model_validate(db_object)

    def get_student_by_id(self,student_id):
        db_response=self.repository.get_student_by_id(student_id)
        return StudentResponse.model_validate(db_response)
