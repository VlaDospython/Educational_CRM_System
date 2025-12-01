from models import Lesson, db
from faker import Faker
from .abstract_service import Service
import random


class LessonsService(Service):
    def __init__(self):
        super().__init__(Lesson)

    def create_one_lesson(self):
        fake = Faker()
        date = fake.date()
        room = random.randint(1, 350)
        teacher_id = 1
        discipline_id = 1

        db.session.add(Lesson(date, room, teacher_id, discipline_id))
        db.session.commit()

        return Lesson(date, room, teacher_id, discipline_id)
