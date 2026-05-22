# util/chatbot.py
import google.genai as google_genai
import os

def advanced_climate_bot(user_query, city, temp, weather):
    """
    Connects to the official Gemini API using the correct model string.
    """
    # ⚠️ Apni asli AIzaSy... waali key yahan quote ke andar likhein
    api_key = (r"GEMINI_API_KEY_GOES_HERE") 
    
    try:
        client = google_genai.Client(api_key=api_key)
        
        system_instruction = (
            f"You are a professional Climate Data Scientist Assistant. "
            f"The user is looking at a live dashboard. Current telemetry data: "
            f"City: {city}, Current Temperature: {temp}°C, Weather Conditions: {weather}. "
            f"Provide highly detailed, scientific, and specific answers based on these metrics."
        )
        
        # 📌 FIX: Model ka naam badalkar 'gemini-2.5-flash' kar diya hai
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_query,
            config={
                'system_instruction': system_instruction,
                'temperature': 0.7
            }
        )
        return response.text
        
    except Exception as e:
        return f"⚠️ API Error Matrix: {str(e)}"