from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def __init__(self, username, email):
        self.username = username
        self.email = email

    def to_dict(self):
        return {"id": self.id, "username": self.username, "email": self.email}


class Students(db.Model):
    __tablename__ = 'students'

    id = db.Column(db.Integer, primary_key=True)
    fullname = db.Column(db.String(100), nullable=False)
    group_id = db.Column(db.Integer)
    email = db.Column(db.String(100), nullable=False)

    def __init__(self, fullname, group_id, email):
        self.fullname = fullname
        self.group_id = group_id
        self.email = email

    def to_dict(self):
        return {"id": self.id, "fullname": self.fullname, "group_id": self.group_id, "email": self.email}


class Teachers(db.Model):
    __tablename__ = 'teachers'

    id = db.Column(db.Integer, primary_key=True)
    fullname = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    discipline_id = db.Column(db.Integer, db.ForeignKey("disciplines.id"), nullable=False)

    def __init__(self, fullname, email, phone, discipline_id):
        self.fullname = fullname
        self.email = email
        self.phone = phone
        self.discipline_id = discipline_id

    def to_dict(self):
        return {"id": self.id, "fullname": self.fullname, "email": self.email, "phone": self.phone,
                "discipline_id": self.discipline_id}


class Lessons(db.Model):
    __tablename__ = 'lessons'

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    room = db.Column(db.String(100), nullable=False)
    teacher_id = db.Column(db.Integer, db.ForeignKey('teachers.id'), nullable=False)
    discipline_id = db.Column(db.Integer, db.ForeignKey('disciplines.id'), nullable=False)

    def __init__(self, date, room, teacher_id, discipline_id):
        self.date = date
        self.room = room
        self.teacher_id = teacher_id
        self.discipline_id = discipline_id

    def to_dict(self):
        return {"id": self.id, "date": self.date, "room": self.room, "teacher_id": self.teacher_id,
                "discipline_id": self.discipline_id}


class Disciplines(db.Model):
    __tablename__ = 'disciplines'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20), nullable=False)
    description = db.Column(db.String(100), nullable=False)
    credits = db.Column(db.Integer, nullable=False)

    def __init__(self, name, description, credits):
        self.name = name
        self.description = description
        self.credits = credits

    def to_dict(self):
        return {"id": self.id, "name": self.name, "description": self.description, "credits": self.credits}


student_lessons = db.Table(
    'student_lessons',
    db.Column('student_id', db.Integer, db.ForeignKey('students.id')),
    db.Column('lesson_id', db.Integer, db.ForeignKey('lessons.id'))
)
