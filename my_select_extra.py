from sqlalchemy import create_engine, func, desc
from sqlalchemy.orm import sessionmaker
from models import Student, Group, Teacher, Subject, Grade

DB_URL = "sqlite:///students.db"
engine = create_engine(DB_URL)
Session = sessionmaker(bind=engine)


# 11. Середній бал, який певний викладач ставить певному студентові (teacher_id=1, student_id=1)
def select_11(teacher_id=1, student_id=1):
    session = Session()
    result = (
        session.query(
            Teacher.fullname,
            Student.fullname,
            func.round(func.avg(Grade.grade), 2).label("avg_grade"),
        )
        .select_from(Grade)
        .join(Subject)
        .join(Teacher)
        .join(Student)
        .filter(Teacher.id == teacher_id, Student.id == student_id)
        .all()
    )
    session.close()
    return result


# 12. Оцінки студентів у певній групі з певного предмета на останньому занятті (group_id=1, subject_id=1)
def select_12(group_id=1, subject_id=1):
    session = Session()
    subq = (
        session.query(func.max(Grade.date_of))
        .join(Student)
        .filter(Student.group_id == group_id, Grade.subject_id == subject_id)
        .scalar_subquery()
    )
    result = (
        session.query(Student.fullname, Grade.grade, Grade.date_of)
        .join(Grade)
        .filter(
            Student.group_id == group_id,
            Grade.subject_id == subject_id,
            Grade.date_of == subq,
        )
        .all()
    )
    session.close()
    return result
