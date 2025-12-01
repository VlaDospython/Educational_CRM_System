from models import Disciplines, db
from faker import Faker
import random
from .abstract_service import Service


class DisciplineService(Service):
    def __init__(self):
        super().__init__(Disciplines)

    def create_one_dis(self):
        credits_list = [10, 11, 12, 13, 16, 20, 25, 28, 30, 32, 36, 40]
        fake = Faker()
        name = fake.name()
        description = fake.email()
        credits = random.choice(credits_list)

        db.session.add(Disciplines(name, description, credits))
        db.session.commit()

        return Disciplines(name, description, credits)
