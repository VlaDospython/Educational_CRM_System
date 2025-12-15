from models import Student, db
from faker import Faker
from .abstract_service import Service


class StudentService(Service):
    def __init__(self):
        super().__init__(Student)

    def create_one(self):
        fake = Faker()
        fullname = fake.name()
        email = fake.email()
        group_id = 1

        db.session.add(Student(fullname, email, group_id))
        db.session.commit()

        return Student(fullname, email, group_id)

    def create(self, fullname, email, group_id):
        fullname = fullname
        email = email
        group_id = group_id

        db.session.add(Student(fullname, email, group_id))
        db.session.commit()

        return Student(fullname, email, group_id)

    def get_all(self):
        return Student.query.all()
