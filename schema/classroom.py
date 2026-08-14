from pydantic import BaseModel

class classroomfrom pydantic import BaseModel

class ClassroomResponse(BaseModel):
    id: int
    class_code: str
    class_name: str
    max_students: int
    status: str

    class Config:
        from_attributes = True