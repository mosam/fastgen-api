
from fastapi import APIRouter, HTTPException
from google.api_core import exceptions
from app.config import model
from app.models import YouTubeRequest, YouTubeResponse
from app.utils import save_output_to_file

router = APIRouter(tags=["YouTube Production"])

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
