# chatbot.py
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
# Initialize the OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_health_response(message: str, language: str = "english") -> str:
    system_instruction = f"""
    You are a highly intelligent and kind health assistant.
    Your job is to only answer health-related queries.
    You must not answer questions unrelated to health.
    You must respond in {language}.
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o", # or "gpt-3.5-turbo"
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": message}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"OpenAI Error: {e}")
        return "I'm sorry, I'm having trouble connecting to my brain right now."