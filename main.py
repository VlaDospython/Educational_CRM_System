from flask import Flask, request, jsonify, render_template
from models import db, User, Teachers, Lessons, Disciplines
from services import UserService

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///test.db'
db.init_app(app)


@app.route("/", methods=["GET"])
def get_main_page():
    return render_template("main.html")


@app.route("/users", methods=["GET"])
def get_users():
    users = User.query.all()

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
    <h1> Users: </h1>
    <table>
    """
    for user in users:
        id = user.id
        username = user.username
        email = user.email

        output += f"<tr><td>{id}</td><td>{username}</td><td>{email}</td></tr>"

    output += '</table>'
    return output


@app.route("/view_all", methods=["GET"])
def get_view_all():
    # students = Students.query.all()
    teachers = Teachers.query.all()
    lessons = Lessons.query.all()
    disciplines = Disciplines.query.all()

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
    <h1> Users: </h1>
    <table>
    """
    # for student in students:
    #     id = user.id
    #     username = user.username
    #     email = user.email
    #
    #     output += f"<tr><td>{id}</td><td>{username}</td><td>{email}</td></tr>"
    #
    # output += '</table>'

    if len(teachers) == 0:
        return 'empty'

    return jsonify(teachers.to_dict()), 201


@app.route("/users", methods=["POST"])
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

        if not user_service.has_entities():
            user_service.create_one()
        # Create other entities

    app.run(port=80)
