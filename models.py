import enum
from sqlalchemy.dialects.mysql import DECIMAL
from db import Base
from sqlalchemy import Column, ForeignKey, CheckConstraint, String, CHAR, Date, Time, Enum, Integer, Boolean



class UserType(enum.Enum):
    student = 1
    professor = 2
    admin = 3


class EventType(enum.Enum):
    conference_event = 1
    workshop_event = 2
    competition_event = 3


class Users(Base):
    __tablename__ = 'users'
    __table_args__ = (
        CheckConstraint("user_id ~ '^[0-9]{5}$'"),
        CheckConstraint("first_name ~ '^[a-zA-Z''-]+$' AND last_name ~ '^[a-zA-Z''-]+$'"),
        CheckConstraint("email ~ '^[a-zA-Z0-9._%+-]{1,64}@[a-zA-Z0-9.-]+.[a-zA-Z]{2,}$'"),
        CheckConstraint("phone_number ~ '^[0-9]{11}$'"),
        #TODO
        # CheckConstraint("province ~ '^[a-zA-Z''&()- ]+$'"),
        CheckConstraint("password ~ '^[0-9]{8}$'"),
    )

    user_id = Column(CHAR(5), nullable=False, primary_key=True)
    first_name = Column(String(20), nullable=False)
    last_name = Column(String(20), nullable=False)
    email = Column(String(320), nullable=False)
    phone_number = Column(String(11), nullable=False)
    province = Column(String(30), nullable=False)
    password = Column(CHAR(8), nullable=False)
    type = Column(Enum(UserType), nullable=False)


class Students(Base):
    __tablename__ = 'students'
    __table_args__ = (
        CheckConstraint("student_id ~ '^[0-9]{5}$'"),
        CheckConstraint("student_number ~ '^[0-9]{10}$'"),
        CheckConstraint("major ~ '^[a-zA-Z''&()- ]+$'"),
        CheckConstraint("university ~ '^[a-zA-Z''&()- ]+$'"),
    )
    student_id = Column(CHAR(5), ForeignKey('users.user_id'), primary_key=True, nullable=False)
    student_number = Column(CHAR(10), nullable=False)
    major = Column(String(30), nullable=False)
    university = Column(String(30), nullable=False)
    # TODO
    academic_year = Column(Integer, nullable=False)


class Professors(Base):
    __tablename__ = 'professors'
    __table_args__ = (
        CheckConstraint("professor_id ~ '^[0-9]{5}$'"),
        CheckConstraint("specialization ~ '^[a-zA-Z''&()- ]+$'"),
        CheckConstraint("university ~ '^[a-zA-Z''&()- ]+$'"),
    )
    professor_id = Column(CHAR(5), ForeignKey('users.user_id'), primary_key=True, nullable=False)
    specialization = Column(String(30), nullable=False)
    university = Column(String(30), nullable=False)
    number_of_papers = Column(Integer, nullable=False)


class Admins(Base):
    __tablename__ = 'admins'
    __table_args__ = (
        CheckConstraint("admin_id ~ '^[0-9]{5}$'"),
    )
    admin_id = Column(CHAR(5), ForeignKey('users.user_id'), primary_key=True, nullable=False)
    organization_name = Column(String(30), nullable=False)
    management_role = Column(String(20), nullable=False)
    access_level = Column(String(20), nullable=False)


class Events(Base):
    __tablename__ = 'events'
    __table_args__ = (
        CheckConstraint("event_id ~ '^[0-9]{5}$'"),
    )
    event_id = Column(CHAR(5), primary_key=True, nullable=False)
    event_name = Column(String(30), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    time = Column(Time, nullable=False)
    duration = Column(Time, nullable=False)
    location = Column(String(30), nullable=True)
    online = Column(Boolean, nullable=True)
    capacity = Column(Integer, nullable=False)
    # TODO
    registration_fee = Column(DECIMAL(10, 2), nullable=False)
    event_type = Column(Enum(EventType), nullable=False)
    description = Column(String(100), nullable=False)
    topic = Column(String(30), nullable=True)


class Competitions(Base):
    __tablename__ = 'competitions'
    __table_args__ = (
        CheckConstraint("competition_id ~ '^[0-9]{5}$'"),
    )
    competition_id = Column(CHAR(5), ForeignKey('events.event_id'), primary_key=True, nullable=False)
    rules = Column(String(200), nullable=False)
    prizes = Column(String(200), nullable=False)
    participants_num = Column(Integer, nullable=False)


class Speakers(Base):
    __tablename__ = 'speakers'
    __table_args__ = (
        CheckConstraint("speaker_id ~ '^[0-9]{5}$'"),
        CheckConstraint("event_id ~ '^[0-9]{5}$'"),
    )
    speaker_id = Column(CHAR(5), ForeignKey('users.user_id'), primary_key=True, nullable=False)
    event_id = Column(CHAR(5), ForeignKey('events.event_id'), primary_key=True, nullable=False)


class Registrations(Base):
    __tablename__ = 'registrations'
    __table_args__ = (
        CheckConstraint("registration_id ~ '^[0-9]{5}$'"),
        CheckConstraint("user_id ~ '^[0-9]{5}$'"),
        CheckConstraint("event_id ~ '^[0-9]{5}$'"),
    )
    registration_id = Column(CHAR(5), primary_key=True, nullable=False)
    user_id = Column(CHAR(5), ForeignKey('users.user_id'), nullable=False)
    event_id = Column(CHAR(5), ForeignKey('events.event_id'), nullable=False)
    r_date = Column(Date, nullable=False)
    confirmed = Column(Boolean, nullable=False)


