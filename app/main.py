from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from google.api_core import exceptions

# Import routers from our modular package
from app.routers import content, youtube, script

app = FastAPI(
    title="AI Content Assistant API",
    description="A highly structured production-ready modular API by Mosam",
    version="2.0.0"
)

# CORS Setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global 429 Quota Exceeded Handler
@app.exception_handler(exceptions.ResourceExhausted)
async def resource_exhausted_exception_handler(request: Request, exc: exceptions.ResourceExhausted):
    return JSONResponse(
        status_code=429,
        content={"detail": "The AI model is temporarily busy due to free-tier rate limits. Please wait a few seconds and try again!"}
    )

# Include Routers
app.include_router(content.router)
app.include_router(youtube.router)
app.include_router(script.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the Modular AI Content Assistant API. Go to /docs to test your clean structure!"}