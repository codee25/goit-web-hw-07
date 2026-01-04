import random
from datetime import datetime, timedelta
from faker import Faker
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Group, Teacher, Subject, Student, Grade

DB_URL = "sqlite:///students.db"
engine = create_engine(DB_URL)
Session = sessionmaker(bind=engine)
session = Session()
fake = Faker("uk_UA")

NUM_STUDENTS = 40
NUM_GROUPS = 3
NUM_TEACHERS = 4
NUM_SUBJECTS = 7
MIN_GRADES = 15
MAX_GRADES = 20

# Groups
groups = [Group(name=f"Група {i+1}") for i in range(NUM_GROUPS)]
session.add_all(groups)
session.commit()

# Teachers
teachers = [Teacher(fullname=fake.name()) for _ in range(NUM_TEACHERS)]
session.add_all(teachers)
session.commit()

# Subjects
subjects = [
    Subject(name=f"Предмет {i+1}", teacher=random.choice(teachers))
    for i in range(NUM_SUBJECTS)
]
session.add_all(subjects)
session.commit()

# Students
students = [
    Student(fullname=fake.name(), group=random.choice(groups))
    for _ in range(NUM_STUDENTS)
]
session.add_all(students)
session.commit()

# Grades
for student in students:
    for subject in subjects:
        for _ in range(random.randint(MIN_GRADES, MAX_GRADES)):
            grade = random.randint(1, 12)
            days_ago = random.randint(1, 120)
            date_of = datetime.now() - timedelta(days=days_ago)
            session.add(
                Grade(
                    student=student,
                    subject=subject,
                    grade=grade,
                    date_of=date_of.date(),
                )
            )
session.commit()
session.close()
