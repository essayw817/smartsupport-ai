from database import SessionLocal, engine
from models import Base, Chat
from fastapi import FastAPI
from dotenv import load_dotenv
import os
from google import genai
from dotenv import load_dotenv
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# Load environment variables
load_dotenv()

app = FastAPI()
Base.metadata.create_all(bind=engine)

# Create Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

class Question(BaseModel):
    question:str
@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.post("/ask")
def ask(q:Question):
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=q.question
    )

    db = SessionLocal()

    chat = Chat(
        question=q.question,
        answer=response.text
    )

    db.add(chat)
    db.commit()
    db.close()

    return {"answer": response.text}