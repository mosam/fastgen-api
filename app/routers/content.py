from fastapi import APIRouter, HTTPException
from google.api_core import exceptions
from app.config import model
from app.models import ContentRequest, ContentResponse
from app.utils import save_output_to_file

router = APIRouter(tags=["General Content"])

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
        
        return ContentResponse(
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
    
