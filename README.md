# 🏥 Digi_Sanjeevani: AI-Powered Health Assistant 

Digi_Sanjeevani is a comprehensive, full-stack medical assistance platform designed to simplify healthcare management. It leverages **OpenAI's GPT-4o** and advanced OCR technologies to analyze medical reports, predict conditions based on symptoms, and connect users with nearby healthcare facilities. 

--- 

## 🚀 Key Features 

### 📄 1. Advanced Medical Report Analysis 
* **Multi-Format Support:** Upload medical reports in `.pdf`, `.png`, `.jpg`, or `.jpeg` formats. 
* **Intelligent Extraction:** Uses **PyMuPDF** for digital PDFs and **Tesseract OCR** for scanned images. 
* **AI Summarization:** Generates human-readable summaries covering findings, diagnosis, and recommendations using **OpenAI**. 

### 🧠 2. AI Symptom Checker 
* **Pattern Recognition:** Analyzes a list of symptoms to suggest possible conditions. 
* **Risk Assessment:** Provides probability percentages and severity levels (Low/Moderate/High). 
* **Actionable Advice:** Delivers immediate health recommendations based on AI insights. 

### 💬 3. Multilingual Health Chatbot 
* **Contextual Assistance:** A kind, intelligent AI assistant that only answers health-related queries. 
* **Language Support:** Seamlessly switch between **English** and **Hindi**. 

### 💊 4. Medicine Recommendation 
* **Disease-Specific Insights:** Provides commonly prescribed medicines for specific diseases. 
* **Safety First:** Includes dosage information and potential side effects for educational awareness. 

### 📍 5. Smart Hospital Locator 
* **Geolocation:** Converts addresses to coordinates using **OpenStreetMap**. 
* **Proximity Search:** Finds nearby hospitals within a customizable radius (default 5km) using the **Overpass API**. 

--- 

## 🛠️ Tech Stack 

* **Backend:** FastAPI (Python) 
* **AI Engine:** OpenAI GPT-4o 
* **Database:** MongoDB Atlas (Asynchronous via Motor) 
* **OCR/PDF:** Tesseract OCR, PyMuPDF (fitz), Pillow (PIL) 
* **Security:** JWT (JSON Web Tokens), Passlib (Bcrypt) 

--- 

## ⚙️ Local Setup Instructions 

### 1. Prerequisites 
* Python 3.10+ 
* [Tesseract OCR Engine](https://tesseract-ocr.github.io/tessdoc/Installation.html) installed on your system. 
* MongoDB Atlas Account. 

### 2. Clone and Environment Setup 
```bash 
git clone [https://github.com/shashwatmani/Digi_Sanjeevanee.git](https://github.com/shashwatmani/Digi_Sanjeevanee.git) 
cd Digi_Sanjeevanee/backend 
3. Create Virtual Environment 

Bash 
python3 -m venv venv 
source venv/bin/activate # On Mac/Linux 
# venv\Scripts\activate # On Windows 
4. Install Dependencies 

Bash 
pip install -r requirements.txt 
5. Configure Environment Variables 

Create a .env file in the backend/ folder: 

Code snippet 
OPENAI_API_KEY=your_openai_api_key_here 
MongoDB_URI=your_mongodb_connection_string 
SECRET_KEY=your_jwt_secret_key 
ALGORITHM=HS256 


⚙️ Full Stack Setup Instructions
1. System Prerequisites

Node.js & npm: Required for the Frontend.

Python 3.10+: Required for the Backend.

Tesseract OCR Engine: Must be installed on your system (e.g., brew install tesseract on Mac).

2. Backend Setup

Bash
# Navigate to backend directory
cd Digi_Sanjeevanee/backend

# Initialize Virtual Environment
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate   # Windows

# Install Dependencies
pip install -r requirements.txt

# Run the Server
uvicorn main:app --reload
Note: Ensure your .env file contains OPENAI_API_KEY, MongoDB_URI, and SECRET_KEY.

3. Frontend Setup

The frontend is built with React and Vite for high performance and rapid development.

Bash
# Navigate to the frontend directory
cd ../frontend

# Install dependencies
npm install

# Start the development server
npm run dev
The UI will typically be available at http://localhost:5173.


📂 API Endpoints Summary 
Method Endpoint Description 
POST /auth/register Register a new user 
POST /chatbot/ Chat with the health assistant 
POST /analyze/report Upload and analyze medical reports 
POST /analyze-symptoms/ Get AI condition predictions 
GET /nearest-hospitals Locate hospitals by address 
🤝 Contributing 
Contributions are welcome! Please fork the repository and create a pull request with your suggested changes. 

📄 License 
Distributed under the MIT License. See LICENSE for more information. 


Developed with ❤️ by Shashwat Mani Tripathi
Project Focus: Final Year B.Tech Computer Science (Uttar Pradesh, India)