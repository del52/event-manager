from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session
from fastapi.templating import Jinja2Templates
from starlette.staticfiles import StaticFiles

from typing import Optional, Annotated
from models import Users, Events, Students, Professors, Admins, UserType, Competitions
from db import SessionLocal, engine, Base
from schemas import UserBase, EventBase, StudentBase, CompetitionBase, ProfessorBase, AdminBase

app = FastAPI()
Base.metadata.create_all(bind=engine)

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]


@app.get("/")
async def root(request: Request, db: db_dependency,
               name: Optional[str] = None,
               online: Optional[bool] = None):
    query = db.query(
        Events.event_name,
        Events.start_date,
        Events.location,
        Events.description
    )
    if name:
        query = query.filter(Events.event_name.ilike(f'%{name}%'))
    if online:
        query = query.filter(Events.online == online)
    query = query.all()
    params = {'name': name, 'online': online}
    return templates.TemplateResponse("events.html", {"request": request, "events": query, "params": params})


@app.get("/user")
async def user(request: Request, db: db_dependency,
               email: Optional[str] = None,
               phone: Optional[str] = None):
    query = db.query(
        Users.first_name,
        Users.last_name,
        Users.type,
        Users.email,
        Users.phone_number
    )
    if email:
        query = query.filter(Users.email.ilike(f'%{email}%'))
    if phone:
        query = query.filter(Users.phone_number.ilike(f'%{phone}%'))
    query = query.all()
    params = {'email': email, 'phone': phone}
    user_types = []
    for i, u in enumerate(query):
        if u[2] == UserType.student:
            user_types.append('Student')
        elif u[2] == UserType.admin:
            user_types.append('Admin')
        else:
            user_types.append('Professor')
    return templates.TemplateResponse("users.html", {"request": request, "data": zip(query, user_types), 'params': params})


@app.get('/event/{event_id}')
async def get_event(event_id: str, db: db_dependency):
    query = db.query(
        Events.event_id,
        Events.event_name,
        Events.start_date,
        Events.end_date,
        Events.capacity,
        Events.location,
        Events.time,
        Events.duration,
        Events.registration_fee,
        Events.online,
        Events.event_type,
        Events.description,
        Events.topic
    ).filter(Events.event_id == event_id)

    query = query.all()

    result = {}
    for i, item in enumerate(query):
        result[i] = {
            'event_id': item[0],
            'event_name': item[1],
            'start_date': item[2],
            'end_date': item[3],
            'capacity': item[4],
            'location': item[5],
            'time': item[6],
            'duration': item[7],
            'registration_fee': item[8],
            'Virtual_Event': item[9],
            'event_type': item[10],
            'description': item[11],
            'topic': item[12],
        }

    return result


@app.get('/user/{user_id}')
async def get_user(user_id: str, db: db_dependency):
    query = db.query(
        Users.user_id,
        Users.first_name,
        Users.last_name,
        Users.email,
        Users.password,
        Users.province,
        Users.phone_number,
        Users.type
    ).filter(Users.user_id == user_id)

    query = query.all()

    result = {}
    for i, item in enumerate(query):
        result[i] = {
            'user_id': item[0],
            'first_name': item[1],
            'last_name': item[2],
            'email': item[3],
            'password': item[4],
            'province': item[5],
            'phone_number': item[6],
            'type': item[7],
        }
    return result


@app.post('/add_event')
async def add_event(event: EventBase, db: db_dependency, comp: CompetitionBase = None):
    db_event = Events(
        event_name=event.event_name,
        start_date=event.start_date,
        end_date=event.end_date,
        capacity=event.capacity,
        location=event.location,
        time=event.time,
        duration=event.duration,
        registration_fee=event.registration_fee,
        online=event.online,
        event_type=event.event_type,
        description=event.description,
        topic=event.topic
    )
    db.add(db_event)

    if event.type == 'Competition':
        db_comp = Competitions(
            competition_id=comp.id,
            rules=comp.rules,
            prizes=comp.prizes,
            participants_num=comp.participants
        )
        db.add(db_comp)

    db.commit()
    db.refresh(db_event)


@app.post('/add_user')
async def add_user(user: UserBase, db: db_dependency, admin: AdminBase = None, student: StudentBase = None,
                   professor: ProfessorBase = None):
    db_user = Users(
        user_id=user.user_id,
        first_name=user.first_name,
        last_name=user.last_name,
        email=user.email,
        password=user.password,
        province=user.province,
        phone_number=user.phone_number,
        type=user.type
    )
    db.add(db_user)

    if user.type == 'admin':
        db_admin = Admins(
            admin_id=admin.admin_id,
            organization_name=admin.organization_name,
            management_role=admin.management_role,
            access_level=admin.access_level
        )
        db.add(db_admin)

    elif user.type == 'professor':
        db_professor = Professors(
            professor_id=professor.professor_id,
            specialization=professor.specialization,
            university=professor.university,
            number_of_papers=professor.number_of_papers,
        )
        db.add(db_professor)

    elif user.type == 'student':
        db_student = Students(
            student_id=student.student_id,
            student_number=student.student_number,
            major=student.major,
            university=student.university,
            academic_year=student.academic_year,
        )
        db.add(db_student)

    db.commit()
    db.refresh(db_user)
