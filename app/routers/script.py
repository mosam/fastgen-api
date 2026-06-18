from fastapi import APIRouter, HTTPException
from google.api_core import exceptions
from app.config import model
from app.models import ScriptRequest, ScriptResponse
from app.utils import save_output_to_file

router = APIRouter(tags=["YouTube Production"])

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