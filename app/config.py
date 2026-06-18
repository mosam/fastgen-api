import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from the root directory
load_dotenv()

# Configure the Gemini API Key securely
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# Initialize and export the model instance
model = genai.GenerativeModel('gemini-2.5-flash')