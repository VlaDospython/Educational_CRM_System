from models import Students, db
from faker import Faker
from .abstract_service import Service


class StudentService(Service):
    def __init__(self):
        super().__init__(Students)

    def create_one_student(self):
        fake = Faker()
        fullname = fake.full_name()
        email = fake.email()
        group_id = 1

        db.session.add(Students(fullname, email, group_id))
        db.session.commit()

        return Students(fullname, email, group_id)
