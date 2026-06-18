from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load the variables from your .env file into the system
load_dotenv()
# Initialize FastAPI
app = FastAPI(
    title="AI Content Assistant API",
    description="A PoC demonstrating FastAPI integrated with Generative AI by Mosam",
    version="1.0.0"
)

# 2. Configure the API Key securely using os.getenv
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize the AI model
model = genai.GenerativeModel('gemini-2.5-flash')

# Define the Input Schema (This was missing!)
class ContentRequest(BaseModel):
    topic: str
    tone: str = "educational"
    max_words: int = 100

#Define the output Schema

class contentResponse(BaseModel):
    topic: str
    generated_content: str

@app.get("/")
async def root():
    return {"message": "Welcome to the AI Content Assistant API. Visit /docs to test the endpoints."}

@app.post("/generate", response_model=contentResponse)
async def generate_content(request: ContentRequest):
    """
    Takes a topic and generates a short AI response based on the requested tone.
    """
    try:
        # Construct the prompt
        prompt = f"Write a {request.max_words}-word {request.tone} explanation about {request.topic}."
        
        # Call the AI model
        response = model.generate_content(prompt)
        
        return contentResponse(
            topic=request.topic,
            generated_content=response.text
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) 