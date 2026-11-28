from fastapi import FastAPI, HTTPException
from app.schemas import IdeaIn, IdeaOut
from app import db
from contextlib import asynccontextmanager

NOT_FOUND = "Predlog nije pronađen"


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.init_db()
    yield


app = FastAPI(
    title="Glas ucenika",
    description="BE radionica fonis",
    version="0.0.1",
    lifespan=lifespan,
)


@app.get("/")
def hello():
    return {"message": "Hello World"}


@app.post("/ideas", response_model=IdeaOut, tags=["predlozi (CRUD)"])
def create_idea(idea: IdeaIn):
    return db.create_ideas(idea.student_name, idea.area, idea.text)


@app.get("/ideas/{idea_id}", response_model=IdeaOut, tags=["predlozi (CRUD)"])
def get_idea(idea_id: int):
    idea = db.get_idea(idea_id)
    if idea is None:
        raise HTTPException(status_code=404, detail=NOT_FOUND)
    return idea
