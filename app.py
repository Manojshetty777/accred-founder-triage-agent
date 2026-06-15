from fastapi import FastAPI, UploadFile, File
import shutil
from parser import extract_text
from llm import analyze_pitch_deck

app = FastAPI(title="Accred Founder Submission Triage Agent")

@app.get("/")
def home():
    return {"message": "Founder Submission Triage Agent Running"}

@app.post("/analyze-deck")
async def analyze_deck(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        return {"error": "Only PDF files are supported"}

    try:
        file_path = f"temp_{file.filename}"

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        text = extract_text(file_path)

        result = analyze_pitch_deck(text)

        return result

    except Exception as e:
        return {"error": str(e)}