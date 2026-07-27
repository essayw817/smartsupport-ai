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

# Create Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

class Question(BaseModel):
    question:str
@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.post("/ask")
def ask(q: Question):
 try:
    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=f"""You are a helpful, friendly customer support assistant for SmartSupport AI.Keep answers clear, concise(2-4 sentences), and professional. If you don't know something, say so honestly instead of guessing.
        
        Customer question:{q.question}""",
    )
    return {"answer": response.text}
 except Exception as e:
    return{"error":str(e)}
