import argparse
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Group, Teacher, Subject, Student

DB_URL = "sqlite:///students.db"
engine = create_engine(DB_URL)
Session = sessionmaker(bind=engine)

parser = argparse.ArgumentParser(description="CLI for CRUD operations")
parser.add_argument(
    "-a", "--action", required=True, choices=["create", "list", "update", "remove"]
)
parser.add_argument(
    "-m", "--model", required=True, choices=["Group", "Teacher", "Subject", "Student"]
)
parser.add_argument("-n", "--name", help="Name for create/update")
parser.add_argument("--id", type=int, help="ID for update/remove")
parser.add_argument("--group_id", type=int, help="Group ID for Student")
parser.add_argument("--teacher_id", type=int, help="Teacher ID for Subject")
args = parser.parse_args()

session = Session()

model_map = {"Group": Group, "Teacher": Teacher, "Subject": Subject, "Student": Student}
Model = model_map[args.model]

if args.action == "create":
    if args.model == "Group":
        obj = Group(name=args.name)
    elif args.model == "Teacher":
        obj = Teacher(fullname=args.name)
    elif args.model == "Subject":
        obj = Subject(name=args.name, teacher_id=args.teacher_id)
    elif args.model == "Student":
        obj = Student(fullname=args.name, group_id=args.group_id)
    session.add(obj)
    session.commit()
    print(f"Created: {obj}")
elif args.action == "list":
    objs = session.query(Model).all()
    for obj in objs:
        print(obj.__dict__)
elif args.action == "update":
    obj = session.query(Model).get(args.id)
    if not obj:
        print("Not found")
    else:
        if args.model == "Group":
            obj.name = args.name
        elif args.model == "Teacher":
            obj.fullname = args.name
        elif args.model == "Subject":
            obj.name = args.name
            if args.teacher_id:
                obj.teacher_id = args.teacher_id
        elif args.model == "Student":
            obj.fullname = args.name
            if args.group_id:
                obj.group_id = args.group_id
        session.commit()
        print(f"Updated: {obj}")
elif args.action == "remove":
    obj = session.query(Model).get(args.id)
    if not obj:
        print("Not found")
    else:
        session.delete(obj)
        session.commit()
        print("Deleted")
session.close()
