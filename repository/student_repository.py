from database import Base,engine,sessionLocal
from model.student_model import Student

class Student_Repository:
    def __init__(self):
        self.connection= sessionLocal()


    def add_student(self,student: Student):
        self.connection.add(student)
        self.connection.flush()
        self.connection.commit()
        self.connection.refresh(student)
        return student
    def get_all_students(self):
        return self.connection.query(Student).all()

    def delele_student(self,student_id: int):
        student=self.connection.query(Student).filter(Student.student_id == student_id).first()
        if student:
            self.connection.delete(student)
            self.connection.commit()
            return "Student deleted"
        return "Student not found"


    def update_student(self,student_id:int,student_payload: dict):
        student=self.connection.query(Student).filter(Student.student_id == student_id).first()
        for key, value in student_payload.items():
            setattr(student, key, value)
        self.connection.commit()
        self.connection.refresh(student)
        return student

    def get_student_by_id(self,student_id: int):
        student=self.connection.query(Student).filter(Student.student_id == student_id).first()
        return student


