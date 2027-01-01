from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Snippet(BaseModel):
    title: str
    lang: str
    code: str

snippets_db = [
    {"id": 1, "title": "Start FastAPI", "lang": "bash", "code": "uvicorn main:app --reload"}
]

@app.get("/")
def home():
    return {"message": "FastAPI is running! Go to /api/snippets"}

@app.get("/api/snippets")
def get_snippets():
    return snippets_db

@app.post("/api/snippets")
def create_snippet(item: Snippet):
    new_item = {"id": len(snippets_db) + 1, **item.model_dump()}
    snippets_db.insert(0, new_item)
    return new_item
