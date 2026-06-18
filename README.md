# FastGen API
A Proof of Concept (PoC) demonstrating a fast, scalable backend integration between **FastAPI** and **Google's Generative AI (Gemini 2.5 Flash)**. 
This project serves as an AI Content Assistant, accepting a topic and a tone from the user, and returning structured, AI-generated content.

## Features
* **Asynchronous Backend:** Built with FastAPI for high performance and speed.
* **LLM Integration:** Seamlessly connects to the `gemini-2.5-flash` model.
* **Environment Security:** Uses `python-dotenv` to keep API credentials secure and out of the source code.
* **Built-in Documentation:** Auto-generated, interactive Swagger UI for immediate endpoint testing without a frontend.

## 🚀 Quick Start Guide

### 1. Prerequisites
* Python 3.8+ installed on your machine.
* A Google Gemini API Key (get one at [Google AI Studio](https://aistudio.google.com/)).

### 2. Clone the Repository
```bash
git clone [https://github.com/yourusername/FastGen-api.git](https://github.com/yourusername/FastGen-api.git)
cd FastGen-api

### 3. Set Up the Virtual Environment (Windows)
Create and activate an isolated Python environment to keep dependencies clean:
python -m venv venv
.\venv\Scripts\activate

**4. Install Dependencies**
Install the required packages:
PowerShell
pip install fastapi uvicorn google-generativeai pydantic python-dotenv

**5. Configure Environment Variables**
Create a file named .env in the root directory of the project and add your API key:
Code snippet
GEMINI_API_KEY="your_actual_api_key_here"

**6. Run the Server**
Start the Uvicorn server with hot-reloading enabled:
PowerShell
uvicorn main:app --reload

🧪 **Testing the API**
Once the server is running, you can test the endpoints directly in your browser.
Navigate to http://127.0.0.1:8000/docs.
Click on the POST /generate endpoint.
Click "Try it out".
Submit a JSON payload like the one below:
**{
  "topic": "The basics of artificial neural networks",
  "tone": "simple and engaging",
  "max_words": 60
}
**

-----------------🛠️ Tech Stack---------------------
Framework: FastAPI
Server: Uvicorn
AI Provider: Google Generative AI
Data Validation: Pydantic
----------------------------------------------------
