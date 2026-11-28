from pydantic import BaseModel, Field 

class IdeaIn(BaseModel):
    student_name: str = Field(min_length=1, max_length=50, examples=["Pera"])
    area: str 
    text: str

class IdeaOut(BaseModel):
    id: int
    student_name: str
    area: str
    text: str
    source: str
    votes: int
    created_at: str
