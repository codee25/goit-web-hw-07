from sqlalchemy import create_engine, func, desc
from sqlalchemy.orm import sessionmaker
from models import Student, Group, Teacher, Subject, Grade

DB_URL = "sqlite:///students.db"
engine = create_engine(DB_URL)
Session = sessionmaker(bind=engine)


# 1. 5 студентів із найбільшим середнім балом з усіх предметів
def select_1():
    session = Session()
    result = (
        session.query(
            Student.fullname, func.round(func.avg(Grade.grade), 2).label("avg_grade")
        )
        .select_from(Grade)
        .join(Student)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .limit(5)
        .all()
    )
    session.close()
    return result


# 2. Студент із найвищим середнім балом з певного предмета (subject_id=1)
def select_2(subject_id=1):
    session = Session()
    result = (
        session.query(
            Student.fullname, func.round(func.avg(Grade.grade), 2).label("avg_grade")
        )
        .select_from(Grade)
        .join(Student)
        .filter(Grade.subject_id == subject_id)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .limit(1)
        .all()
    )
    session.close()
    return result


# 3. Середній бал у групах з певного предмета (subject_id=1)
def select_3(subject_id=1):
    session = Session()
    result = (
        session.query(
            Group.name, func.round(func.avg(Grade.grade), 2).label("avg_grade")
        )
        .select_from(Grade)
        .join(Student)
        .join(Group)
        .filter(Grade.subject_id == subject_id)
        .group_by(Group.id)
        .all()
    )
    session.close()
    return result


# 4. Середній бал на потоці (по всій таблиці оцінок)
def select_4():
    session = Session()
    result = session.query(
        func.round(func.avg(Grade.grade), 2).label("avg_grade")
    ).one()
    session.close()
    return result


# 5. Які курси читає певний викладач (teacher_id=1)
def select_5(teacher_id=1):
    session = Session()
    result = session.query(Subject.name).filter(Subject.teacher_id == teacher_id).all()
    session.close()
    return result


# 6. Список студентів у певній групі (group_id=1)
def select_6(group_id=1):
    session = Session()
    result = session.query(Student.fullname).filter(Student.group_id == group_id).all()
    session.close()
    return result


# 7. Оцінки студентів у окремій групі з певного предмета (group_id=1, subject_id=1)
def select_7(group_id=1, subject_id=1):
    session = Session()
    result = (
        session.query(Student.fullname, Grade.grade, Grade.date_of)
        .join(Grade)
        .filter(Student.group_id == group_id, Grade.subject_id == subject_id)
        .all()
    )
    session.close()
    return result


# 8. Середній бал, який ставить певний викладач зі своїх предметів (teacher_id=1)
def select_8(teacher_id=1):
    session = Session()
    result = (
        session.query(
            Teacher.fullname, func.round(func.avg(Grade.grade), 2).label("avg_grade")
        )
        .select_from(Grade)
        .join(Subject)
        .join(Teacher)
        .filter(Teacher.id == teacher_id)
        .all()
    )
    session.close()
    return result


# 9. Список курсів, які відвідує студент (student_id=1)
def select_9(student_id=1):
    session = Session()
    result = (
        session.query(Subject.name)
        .join(Grade)
        .filter(Grade.student_id == student_id)
        .group_by(Subject.id)
        .all()
    )
    session.close()
    return result


# 10. Список курсів, які певному студенту читає певний викладач (student_id=1, teacher_id=1)
def select_10(student_id=1, teacher_id=1):
    session = Session()
    result = (
        session.query(Subject.name)
        .join(Grade)
        .filter(Grade.student_id == student_id, Subject.teacher_id == teacher_id)
        .group_by(Subject.id)
        .all()
    )
    session.close()
    return result
