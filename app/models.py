from pydantic import BaseModel

# Define the Input Schema (This was missing!)
class ContentRequest(BaseModel):
    topic: str
    tone: str = "educational"
    max_words: int = 100

#Define the output Schema

class ContentResponse(BaseModel):
    topic: str
    generated_content: str

# --- NEW YOUTUBE METADATA ENDPOINT ---

class YouTubeRequest(BaseModel):
    video_concept: str
    character_name: str = ""  # Optional character to feature
    target_audience: str = "young children and toddlers"

class YouTubeResponse(BaseModel):
    concept: str
    generated_metadata: str


    # --- NEW VIDEO SCRIPT GENERATOR ENDPOINT ---

class ScriptRequest(BaseModel):
    video_idea: str
    characters: list[str] = []  # List of characters to include, e.g., ["Praa the strawberry"]
    target_duration_seconds: int = 60

class ScriptResponse(BaseModel):
    video_idea: str
    generated_script: str