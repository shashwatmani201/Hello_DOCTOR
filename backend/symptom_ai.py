import os
import json
from dotenv import load_dotenv
from openai import OpenAI  # ✅ Switch to OpenAI

load_dotenv()

# ✅ Initialize OpenAI Client
client_ai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_symptoms_with_ai(symptoms: list[str]) -> dict:
    prompt = f"""
    Based on these symptoms: {', '.join(symptoms)}, provide a JSON object containing:
    {{
      "possibleConditions": [
        {{ "name": "Condition Name", "probability": "probability_in_percent (0-100)" }}
      ],
      "recommendations": [
        "Recommendation 1",
        "Recommendation 2"
      ],
      "severity": "Low" or "Moderate" or "High"
    }}
    Only return valid JSON. Do not include markdown blocks like ```json.
    """

    try:
        # ✅ Updated to OpenAI Chat Completion
        response = client_ai.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a helpful medical diagnostic assistant. Always respond in valid JSON format."},
                {"role": "user", "content": prompt}
            ],
            response_format={ "type": "json_object" } # ✅ Forces OpenAI to return valid JSON
        )
        
        response_text = response.choices[0].message.content.strip()
        print("OpenAI Response:", response_text)

        return json.loads(response_text)

    except Exception as e:
        print(f"Symptom AI Error: {str(e)}")
        raise ValueError(f"Failed to analyze symptoms: {str(e)}")