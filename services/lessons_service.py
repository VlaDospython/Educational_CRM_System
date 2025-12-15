from models import Lesson, db
from faker import Faker
from .abstract_service import Service
import random
from datetime import datetime


class LessonsService(Service):
    def __init__(self):
        super().__init__(Lesson)

    def create_one(self):
        fake = Faker()
        date_str = str(fake.date_time())
        date_format = '%Y-%m-%d %H:%M:%S'

        date_obj = datetime.strptime(date_str, date_format)

        room = random.randint(1, 350)
        teacher_id = 1
        discipline_id = 1

        db.session.add(Lesson(date_obj, room, teacher_id, discipline_id))
        db.session.commit()

        return Lesson(date_obj, room, teacher_id, discipline_id)

    def get_all(self):
        return Lesson.query.all()
