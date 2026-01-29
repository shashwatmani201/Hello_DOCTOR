import os
import io
from datetime import datetime
from fastapi import APIRouter, UploadFile, File, HTTPException
from pymongo import MongoClient
from openai import OpenAI  # ✅ Using OpenAI
import fitz  # PyMuPDF
from dotenv import load_dotenv
from PIL import Image

load_dotenv()

# ✅ Initialize OpenAI Client
client_ai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# MongoDB setup
client = MongoClient(os.getenv("MongoDB_URI"))
db = client.digi_sanjeevani
report_collection = db["medical_reports"]

router = APIRouter()

PROMPT_TEMPLATE = (
    "You are an AI-powered medical report summarizer. Given a raw medical report text, generate a well-structured, "
    "clear, and human-readable summary. Focus on key medical details such as patient information, referring doctor, "
    "tests performed, findings, diagnosis, and recommendations. Present the information in a natural flow, avoiding bullet points "
    "and unnecessary formatting. Ensure accuracy and coherence. Here is the medical report:\n\n{report_text}"
)

@router.post("/analyze-report")
async def analyze_report(file: UploadFile = File(...)):
    if not (file.filename.endswith(".txt") or file.filename.endswith((".png", ".jpg", ".jpeg", ".pdf"))):
        raise HTTPException(status_code=400, detail="Only .txt, .pdf, and image files are supported")

    content = await file.read()
    
    # Text Extraction Logic
    if file.filename.endswith(".txt"):
        report_text = content.decode("utf-8")
    elif file.filename.endswith(".pdf"):
        report_text = extract_text_from_pdf(content)
    else:
        report_text = extract_text_from_image(content)

    if not report_text.strip():
        raise HTTPException(status_code=400, detail="No text found in the uploaded file")

    prompt = PROMPT_TEMPLATE.format(report_text=report_text)

    try:
        # ✅ Fixed OpenAI Chat Completion
        response = client_ai.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a medical assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        insights = response.choices[0].message.content.strip()

        # ✅ Restored MongoDB Saving Logic
        report_entry = {
            "filename": file.filename,
            "upload_time": datetime.utcnow(),
            "report_text": report_text,
            "insights": insights,
        }
        report_collection.insert_one(report_entry)

        return {
            "filename": file.filename,
            "insights": insights
        }

    except Exception as e:
        # ✅ This 'except' block fixes your SyntaxError
        print(f"Analysis Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

def extract_text_from_pdf(content: bytes) -> str:
    try:
        doc = fitz.open(stream=content, filetype="pdf")
        return "\n".join([page.get_text() for page in doc]).strip()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF error: {str(e)}")

def extract_text_from_image(content: bytes) -> str:
    try:
        import pytesseract
        image = Image.open(io.BytesIO(content))
        return pytesseract.image_to_string(image).strip()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OCR error: {str(e)}")