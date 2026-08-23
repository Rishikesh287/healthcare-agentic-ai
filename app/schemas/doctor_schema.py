from pydantic import BaseModel


class DoctorCreateRequest(BaseModel):
    name: str
    email: str
    specialization: str
    experience: int
    department_id: int


class DoctorResponse(BaseModel):
    id: int
    name: str
    email: str
    specialization: str
    experience: int
    department_id: int

    class Config:
        from_attributes = True