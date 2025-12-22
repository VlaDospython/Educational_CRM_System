from flask import Flask, request, jsonify, render_template
from models import db, User, Student, Teacher, Lesson, Discipline
from services import UserService, StudentService, TeacherService, LessonsService, DisciplineService

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///test.db'
db.init_app(app)


@app.route("/", methods=["GET"])
def get_main_page():
    return render_template("main.html")


@app.route("/users", methods=["GET"])
def get_users():
    users = UserService().get_all()
    return render_template("user_page.html", users=users)


@app.route("/students", methods=["GET"])
def get_students():
    studs = StudentService().get_all()
    return render_template("students.html", studs=studs)


# TODO: зробити перевірку на null(none) для усіх полів, бо з'являються записи пустишки
# TODO: на інтерфейсі треба поле, щоб можна було передавати group_id (int)
@app.route("/api/students", methods=["POST"])
def add_student():
    data = request.get_json()
    if not data:
        return jsonify({"error": "not enough information"}), 400

    fullname = data.get("fullname")
    email = data.get("email")
    group_id = data.get("group_id", 1)

    if (not isinstance(fullname, str) or not fullname.strip()
            or not isinstance(email, str) or not email.strip()
            or not isinstance(group_id, int)
    ):
        return jsonify({"error": "invalid student data"}), 400

    service = StudentService()
    new_student = service.create(
        fullname.strip(),
        email.strip(),
        group_id
    )

    # service = StudentService()
    # new_student = service.create(
    #     data['fullname'],
    #     data['email'],
    #     1,
    # )

    return jsonify(new_student.to_dict()), 201


@app.route("/view_all", methods=["GET"])
def get_view_all():
    students = Student.query.all()
    teachers = Teacher.query.all()
    lessons = Lesson.query.all()
    disciplines = Discipline.query.all()

    output = """
    <style>
        table {
            border-collapse: collapse;
        }
        td {
            border: 1px solid #000000;
            padding: 10px;
        }
    </style>
    <h1> Students: </h1>
    <table>
    """
    for student in students:
        id = student.id
        fullname = student.fullname
        email = student.email
        group_id = student.group_id

        output += f"<tr><td>{id}</td><td>{fullname}</td><td>{email}</td><td>{group_id}</td></tr>"

    output += '</table>'

    for teacher in teachers:
        id = teacher.id
        fullname = teacher.fullname
        email = teacher.email
        phone = teacher.phone
        discipline_id = teacher.discipline_id

        output += """
        <h1> Teachers: </h1>
        <table>
        """
        output += f"<tr><td>{id}</td><td>{fullname}</td><td>{email}</td><td>{phone}</td><td>{discipline_id}</td></tr>"

    output += '</table>'

    for lesson in lessons:
        id = lesson.id
        date = lesson.date
        room = lesson.room
        teacher_id = lesson.teacher_id
        discipline_id = lesson.discipline_id

        output += """
        <h1> Lessons: </h1>
        <table>
        """
        output += f"<tr><td>{id}</td><td>{date}</td><td>{room}</td><td>{teacher_id}</td><td>{discipline_id}</td></tr>"

    output += '</table>'

    for discipline in disciplines:
        id = discipline.id
        name = discipline.name
        description = discipline.description
        credits = discipline.credits

        output += """
        <h1> Disciplines: </h1>
        <table>
        """
        output += f"<tr><td>{id}</td><td>{name}</td><td>{description}</td><td>{credits}</td></tr>"

    output += '</table>'

    # if len(disciplines) == 0:
    #     return 'empty'

    return output


@app.route("/api/users", methods=["POST"])
def add_user():
    data = request.get_json()
    if not data or "username" not in data or "email" not in data:
        return jsonify({"error": "username and email required"}), 400

    new_user = User(data["username"], data["email"])
    db.session.add(new_user)
    db.session.commit()
    return jsonify(new_user.to_dict()), 201


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        user_service = UserService()
        student_service = StudentService()
        teacher_service = TeacherService()
        lessons_service = LessonsService()
        disciplines_service = DisciplineService()

        if not user_service.has_entities():
            user_service.create_one()
        # Create other entities
        if not student_service.has_entities():
            student_service.create_one()
        if not teacher_service.has_entities():
            teacher_service.create_one()
        if not lessons_service.has_entities():
            lessons_service.create_one()
        if not disciplines_service.has_entities():
            disciplines_service.create_one()

    app.run(port=80)
