import os
import io
import json
from PIL import Image
import pytesseract
import fitz  # PyMuPDF
from fastapi import FastAPI, UploadFile, File, Query, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv  # ✅ Fixed NameError

# ✅ Switch to OpenAI
from openai import OpenAI

# Internal module imports
from hospital_locator import get_nearby_hospitals, get_coordinates
from doctor_consultation import router as doctor_router
from medicine_recommendation import router as medicine_router
from auth import auth_router
from reportanalyser import router as report_analyzer_router
from symptom_ai import analyze_symptoms_with_ai
from chatbot import get_health_response

# Initialize FastAPI
app = FastAPI()

# ✅ Load environment variables before initializing client
load_dotenv()

# ✅ Initialize OpenAI Client
client_ai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Include authentication routes
app.include_router(auth_router, prefix="/auth")

@app.get("/")
async def root():
    return {"message": "Welcome to Digi_Sanjeevani API"}

# ✅ Extract text from PDF
def extract_text_from_pdf(pdf_bytes):
    text = ""
    pdf_document = fitz.open(stream=pdf_bytes, filetype="pdf")
    for page in pdf_document:
        text += page.get_text()
    return text

# ✅ Extract text from Image (OCR)
def extract_text_from_image(image_bytes):
    image = Image.open(io.BytesIO(image_bytes))
    text = pytesseract.image_to_string(image)
    return text

# ✅ Send extracted text to OpenAI for structuring
def get_structured_data(extracted_text):
    prompt = f"""
    Extract and structure the following medical report into a JSON format:
    {{
        "patient_details": {{
            "name": "Name",
            "age": "Age",
            "gender": "Gender"
        }},
        "test_results": [
            {{
                "test_name": "Test Name",
                "observed_value": "Value",
                "unit": "Unit",
                "reference_interval": "Reference Range"
            }}
        ],
        "additional_notes": "Any additional information"
    }}

    Report text: {extracted_text}
    """
    
    try:
        # ✅ Using OpenAI instead of Gemini
        response = client_ai.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a medical data assistant. Only return valid JSON."},
                {"role": "user", "content": prompt}
            ],
            response_format={ "type": "json_object" }
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        print(f"Structuring Error: {e}")
        return {"error": "Failed to structure data with AI"}

# ✅ API Endpoint to Upload and Analyze Medical Report
@app.post("/analyze/report")
async def analyze_report(file: UploadFile = File(...)):
    file_bytes = await file.read()

    if file.filename.endswith(".pdf"):
        extracted_text = extract_text_from_pdf(file_bytes)
    elif file.filename.endswith((".png", ".jpg", ".jpeg")):
        extracted_text = extract_text_from_image(file_bytes)
    else:
        raise HTTPException(status_code=400, detail="Unsupported file format. Please upload a PDF or image.")

    structured_data = get_structured_data(extracted_text)
    return {"filename": file.filename, "structured_report": structured_data}

# ✅ Symptom-based AI Prediction
class SymptomInput(BaseModel):
    symptoms: list[str]

@app.post("/analyze-symptoms/")
async def analyze_symptoms(data: SymptomInput):
    try:
        result = analyze_symptoms_with_ai(data.symptoms)
        return result
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))

# ✅ Find Nearest Hospitals
@app.get("/nearest-hospitals")
async def nearest_hospitals(address: str, radius: int = Query(5000, description="Search radius in meters")):
    lat, lon = get_coordinates(address)
    if lat is None or lon is None:
        raise HTTPException(status_code=400, detail="Invalid address or location not found")

    hospitals = get_nearby_hospitals(lat, lon, radius)
    return {"address": address, "latitude": lat, "longitude": lon, "hospitals": hospitals}

# ✅ Include Additional Routes
app.include_router(doctor_router, prefix="/api", tags=["Doctor Consultation"])
app.include_router(medicine_router, prefix="/medicine", tags=["Medicine Recommendation"])
app.include_router(report_analyzer_router, prefix="/report")

# ✅ Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    language: str  # "english" or "hindi"

@app.post("/chatbot/")
def chatbot_response(req: ChatRequest):
    try:
        response_text = get_health_response(req.message, req.language)
        return {"response": response_text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OpenAI Chat failed: {str(e)}")

# ✅ Run FastAPI app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)