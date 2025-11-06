import enum
import decimal
from datetime import date, time
from pydantic import BaseModel, Field


class UserType(str, enum.Enum):
    student = 1
    professor = 2
    admin = 3

class EventType(enum.Enum):
    conference_event = 1
    workshop_event = 2
    competition_event = 3


class UserBase(BaseModel):
    user_id: str = Field(..., pattern='^[0-9]{5}$')
    first_name: str = Field(..., pattern='^[a-zA-Z''-]+$')
    last_name: str = Field(..., pattern='^[a-zA-Z''-]+$')
    email: str = Field(..., pattern='^[a-zA-Z0-9._%+-]{1,64}@[a-zA-Z0-9.-]+.[a-zA-Z]{2,}$')
    phone_number: str = Field(..., pattern='^[0-9]{11}$')
    province: str = Field(..., pattern='^[a-zA-Z''&()-]+$')
    password: str = Field(..., pattern='^[0-9]{8}$')
    type: UserType

    class Config:
        from_attributes = True


class StudentBase(BaseModel):
    student_id: str = Field(..., pattern='^[0-9]{5}$')
    student_number: str = Field(..., pattern='^[0-9]{10}$')
    major: str = Field(..., pattern='^[a-zA-Z''&()-]+$')
    university: str = Field(..., pattern='^[a-zA-Z''&()-]+$')
    academic_year: int

    class Config:
        from_attributes = True


class ProfessorBase(BaseModel):
    professor_id: str = Field(..., pattern='^[0-9]{5}$')
    specialization: str = Field(..., pattern='^[a-zA-Z''&()-]+$')
    university: str = Field(..., pattern='^[a-zA-Z''&()-]+$')
    number_of_papers: int

    class Config:
        from_attributes = True


class AdminBase(BaseModel):
    __tablename__ = 'admin'
    admin_id: str
    organization_name: str
    management_role: str
    access_level: str

    class Config:
        from_attributes = True


class EventBase(BaseModel):
    event_id: str = Field(..., pattern='^[0-9]{5}$')
    event_name: str
    start_date: date
    end_date: date
    time: time
    location: str
    capacity: int
    online : bool
    duration: time
    registration_fee: decimal.Decimal
    event_type: EventType
    description: str
    topic : str

    class Config:
        from_attributes = True



class CompetitionBase(BaseModel):

    id : str = Field(..., pattern='^[0-9]{5}$')
    rules : str
    prizes : str
    participants : int

    class Config:
        from_attributes = True

class SpeakerBase(BaseModel):
    id: str = Field(..., pattern='^[0-9]{5}$')
    event_id: str = Field(..., pattern='^[0-9]{5}$')


class RegistrationBase(BaseModel):

    id : str = Field(..., pattern='^[0-9]{5}$')
    user_id : str = Field(..., pattern='^[0-9]{5}$')
    event_id : str = Field(..., pattern='^[0-9]{5}$')
    r_date : date
    confirmed : bool = Field(..., pattern='^[a-zA-Z]$')

    class Config:
        from_attributes = True


