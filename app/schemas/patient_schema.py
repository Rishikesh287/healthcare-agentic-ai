from pydantic import BaseModel


class PatientRegisterRequest(BaseModel):
    name: str
    email: str
    age: int
    gender: str
    phone: str
    address: str
    blood_group: str


class PatientResponse(BaseModel):
    message: str