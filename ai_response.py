from config import GEMINI_API_KEY
import google.generativeai as genai

genai.configure(api_key=GEMINI_API_KEY)

def get_ai_response(promt:str)->str:
    model=genai.GenerativeModel('gemini-1.5-flash')
    response=model.generate_content(promt)
    return response.text