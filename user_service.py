from models import User, db
from faker import Faker


def create_one_user():
    fake = Faker()
    username = fake.user_name()
    email = fake.email()

    db.session.add(User(username, email))
    db.session.commit()

    return User(username, email)


# def generate_user():
#     username = fake.user_name()
#     email = fake.email()
#     return User(username, email)

#     return f"User(username='{self.username}', email='{self.email}')"
# def __repr__(self):

def has_users():
    if User.query.first():
        return True
    return False
