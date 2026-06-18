from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware  # ADDED FOR FRONTEND CONNECTION
import google.generativeai as genai
from google.api_core import exceptions  # ADDED TO CATCH GEMINI ERRORS
import os
from dotenv import load_dotenv
from datetime import datetime  # <-- NEW: Used for timestamps

# Load the variables from your .env file into the system
load_dotenv()
# Initialize FastAPI
app = FastAPI(
    title="AI Content Assistant API",
    description="A PoC demonstrating FastAPI integrated with Generative AI by Mosam",
    version="1.0.0"
)


# 1. ADD CORS MIDDLEWARE
# This allows API to safely receive requests from other origins (like your frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins, change to specific domains in production
    allow_credentials=True,
    allow_methods=["*"],  # Allows all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

# 2. Configure the API Key securely using os.getenv
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize the AI model
model = genai.GenerativeModel('gemini-2.5-flash')


# --- HELPER FUNCTION TO SAVE FILES ---
def save_output_to_file(category: str, content: str) -> str:
    """
    Creates an 'outputs' folder and saves the AI text into a timestamped .txt file.
    """
    os.makedirs("outputs", exist_ok=True)  # Creates the folder if it doesn't exist
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = f"outputs/{category}_{timestamp}.txt"
    
    with open(filepath, "w", encoding="utf-8") as file:
        file.write(content)
        
    return filepath


# Define the Input Schema (This was missing!)
class ContentRequest(BaseModel):
    topic: str
    tone: str = "educational"
    max_words: int = 100

#Define the output Schema

class contentResponse(BaseModel):
    topic: str
    generated_content: str


# 2. ADD CUSTOM ERROR HANDLER FOR GEMINI RATE LIMITS (429)
@app.exception_handler(exceptions.ResourceExhausted)
async def resource_exhausted_exception_handler(request: Request, exc: exceptions.ResourceExhausted):
    """
    Catches Google API 429 errors gracefully and returns a clean, user-friendly response.
    """
    return JSONResponse(
        status_code=429,
        content={
            "detail": "The AI model is temporarily busy due to free-tier rate limits. Please wait a few seconds and try again!"
        }
    )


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

        # Save to file
        saved_path = save_output_to_file("content", response.text)
        
        return contentResponse(
            topic=request.topic,
            generated_content=response.text,
            saved_to=saved_path
        )
    except exceptions.ResourceExhausted:
        # Let this specific error bubble up to our custom exception handler!
        raise
    except exceptions.GoogleAPICallError as e:
        raise HTTPException(status_code=500, detail=f"Google API Error: {e.message}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

# --- NEW YOUTUBE METADATA ENDPOINT ---

class YouTubeRequest(BaseModel):
    video_concept: str
    character_name: str = ""  # Optional character to feature
    target_audience: str = "young children and toddlers"

class YouTubeResponse(BaseModel):
    concept: str
    generated_metadata: str

@app.post("/youtube-metadata", response_model=YouTubeResponse)
async def generate_youtube_metadata(request: YouTubeRequest):
    """
    Generates an optimized YouTube title, description, and tags for animated content.
    """
    try:
        # Construct a highly specific prompt for the AI
        character_context = f" featuring a character named {request.character_name}" if request.character_name else ""
        
        prompt = f"""
        You are an expert YouTube strategist for animated children's channels. 
        Create SEO-optimized metadata for a video about: "{request.video_concept}"{character_context}.
        The target audience is {request.target_audience}.
        
        Please format your response exactly like this:
        **Title:** (Provide 1 catchy, click-friendly title)
        **Description:** (Provide a 2-paragraph engaging description, including a call to action to subscribe)
        **Tags:** (Provide a comma-separated list of 10-15 highly searched tags)
        """
        
        # Call the AI model
        response = model.generate_content(prompt)
        
        saved_path = save_output_to_file("youtube_meta", response.text)

        return YouTubeResponse(
            concept=request.video_concept,
            generated_metadata=response.text,
            saved_to=saved_path
        )
    except exceptions.ResourceExhausted:
        raise
    except exceptions.GoogleAPICallError as e:
        raise HTTPException(status_code=500, detail=f"Google API Error: {e.message}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))    
    

    # --- NEW VIDEO SCRIPT GENERATOR ENDPOINT ---

class ScriptRequest(BaseModel):
    video_idea: str
    characters: list[str] = []  # List of characters to include, e.g., ["Praa the strawberry"]
    target_duration_seconds: int = 60

class ScriptResponse(BaseModel):
    video_idea: str
    generated_script: str

@app.post("/video-script", response_model=ScriptResponse)
async def generate_video_script(request: ScriptRequest):
    """
    Generates a structured animation script with explicit Visual/Blender cues and Narration.
    """
    try:
        # Format the characters list safely
        characters_str = ", ".join(request.characters) if request.characters else "fun animated characters"
        
        prompt = f"""
        You are an expert scriptwriter and storyboard director for a highly successful 3D children's animation channel.
        Write a complete, production-ready script based on this idea: "{request.video_idea}".
        
        Target Video Length: Approximately {request.target_duration_seconds} seconds.
        Characters to feature: {characters_str}.
        Audience: Toddlers and young children (vibrant, simple language, engaging pacing).
        
        Please structure the output as a chronological sequence of scenes. For each scene, provide exactly:
        - **Scene [Number]: [Scene Title]**
        - **Visual Animation Cues (for Blender):** (Describe character movements, expressions, backgrounds, and camera actions clearly)
        - **Audio & Sound Effects (SFX):** (Describe background music shifts or sound effects like 'pop', 'sparkle', or 'giggle')
        - **Narration / Dialogue:** (The spoken voiceover or what characters say, kept short and easy for children to understand)
        """
        
        # Call the AI model
        response = model.generate_content(prompt)

        saved_path = save_output_to_file("video_script", response.text)
        
        return ScriptResponse(
            video_idea=request.video_idea,
            generated_script=response.text,
            saved_to=saved_path
        )
    except exceptions.ResourceExhausted:
        raise
    except exceptions.GoogleAPICallError as e:
        raise HTTPException(status_code=500, detail=f"Google API Error: {e.message}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))