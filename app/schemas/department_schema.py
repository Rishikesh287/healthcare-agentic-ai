from pydantic import BaseModel


class DepartmentCreateRequest(BaseModel):
    name: str
    description: str


class DepartmentResponse(BaseModel):
    id: int
    name: str
    description: str | None = None

    class Config:
        from_attributes = True