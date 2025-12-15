from models import User, db
from faker import Faker
from .abstract_service import Service


class UserService(Service):
    def __init__(self):
        super().__init__(User)

    def create_one(self):
        fake = Faker()
        username = fake.user_name()
        email = fake.email()

        db.session.add(User(username, email))
        db.session.commit()

        return User(username, email)

    def get_all(self):
        return User.query.all()


