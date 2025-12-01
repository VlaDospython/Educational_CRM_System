from models import Teachers, db
from faker import Faker
from .abstract_service import Service


class TeacherService(Service):
    def __init__(self):
        super().__init__(Teachers)

    def create_one_teacher(self):
        fake = Faker()
        fullname = fake.full_name()
        email = fake.email()
        phone = fake.phone_number()
        discipline_id = 1

        db.session.add(Teachers(fullname, email, phone, discipline_id))
        db.session.commit()

        return Teachers(fullname, email, phone, discipline_id)
