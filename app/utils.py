import os
from datetime import datetime  # <-- NEW: Used for timestamps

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

