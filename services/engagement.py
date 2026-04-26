import os
import google.generativeai as genai
from dotenv import load_dotenv
import json

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if api_key and api_key != "your_gemini_api_key_here":
    genai.configure(api_key=api_key)

def generate_chat_response(message, history):
    if not api_key or api_key == "your_gemini_api_key_here":
        return {
            "reply": "API key not configured. Mock reply: That sounds great! Could you tell me more about your availability and salary expectations?",
            "interest_score": 75
        }
        
    prompt = "You are an AI recruiter engaging a shortlisted candidate. Be polite, professional, and ask them about their interest in the role, availability, and expectations. Try to score their interest level from 0 to 100 based on their responses. Return your answer in JSON format exactly like this: {\"reply\": \"your text\", \"interest_score\": 80}\n\nHere is the conversation history:\n"
    
    for msg in history:
        prompt += f"{msg['role']}: {msg['content']}\n"
        
    prompt += f"user: {message}\nassistant:"
    
    try:
        model = genai.GenerativeModel('gemini-2.0-flash')
        response = model.generate_content(prompt)
        text = response.text.strip()
        
        # Clean up response text if Gemini wraps it in markdown blocks
        if text.startswith('```json'):
            text = text[7:]
        if text.startswith('```'):
            text = text[3:]
        if text.endswith('```'):
            text = text[:-3]
            
        result = json.loads(text.strip())
        return result
    except Exception as e:
        print(f"Error in chat: {e}")
        return {
            "reply": "I'm having trouble connecting to my servers right now.",
            "interest_score": 0
        }
