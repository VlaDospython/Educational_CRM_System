from models import Teacher, db
from faker import Faker
from .abstract_service import Service


class TeacherService(Service):
    def __init__(self):
        super().__init__(Teacher)

    def create_one(self):
        fake = Faker()
        fullname = fake.name()
        email = fake.email()
        phone = fake.phone_number()
        discipline_id = 1

        db.session.add(Teacher(fullname, email, phone, discipline_id))
        db.session.commit()

        return Teacher(fullname, email, phone, discipline_id)

    def get_all(self):
        return Teacher.query.all()
