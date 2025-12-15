from models import Discipline, db
import random
from .abstract_service import Service


class DisciplineService(Service):
    def __init__(self):
        super().__init__(Discipline)

    def create_one(self):
        credits_list = [10, 11, 12, 13, 16, 20, 25, 28, 30, 32, 36, 40]
        disciplines_dict = {
            "Mathematics": "General study of numbers, equations, logic and problem solving.",
            "Algebra": "A branch of mathematics dealing with variables, formulas and abstract relationships.",
            "Geometry": "Study of shapes, figures, angles and spatial relationships.",
            "Physics": "Science of matter, energy, motion and physical laws of the universe.",
            "Chemistry": "Study of substances, their properties, reactions and chemical processes.",
            "Biology": "Science of living organisms, cells, evolution and life processes.",
            "Geography": "Study of Earth, maps, climates, landscapes and natural resources.",
            "History": "Study of past events, civilizations and historical processes.",
            "Ukrainian Language": "Study of Ukrainian grammar, vocabulary, writing and language structure.",
            "Ukrainian Literature": "Study of Ukrainian literary works, authors and literary analysis.",
            "English": "Study of English grammar, vocabulary, reading and communication skills.",
            "Computer Science": "Study of programming, algorithms, hardware, software and digital systems.",
            "Physical Education": "Sports, physical activity, fitness development and motor skills.",
            "Art": "Study and practice of drawing, painting and visual creativity.",
            "Music": "Study of rhythm, notes, instruments, composition and singing.",
            "Economics": "Study of markets, money, resources, supply and demand.",
            "Civil Education": "Study of society, rights, responsibilities and civic values.",
            "Astronomy": "Study of planets, stars, galaxies and the structure of the universe.",
            "Technology": "Practical work with materials, tools and basic engineering tasks.",
            "Health Education": "Study of human health, safety, hygiene and well-being."
        }

        name = random.choice(list(disciplines_dict.keys()))
        description = disciplines_dict[name]
        credits = random.choice(credits_list)

        db.session.add(Discipline(name, description, credits))
        db.session.commit()

        return Discipline(name, description, credits)

    def get_all(self):
        return Discipline.query.all()
