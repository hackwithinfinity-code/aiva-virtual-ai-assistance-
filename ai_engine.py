import os
from groq import Groq

# 🔴 YETHE TUMCHI API KEY PASTE KARA (Inverted commas chya aat)
GROQ_API_KEY = "" 

# Initialize the Groq client
client = Groq(api_key=GROQ_API_KEY)

def get_ai_response(user_input):
    """Aiva's new Super-fast Groq Brain"""
    try:
        # Llama 3 model (8 Billion parameters) - 800 words per second!
       # Extract and return the reply
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are Aiva, a highly intelligent, fast, and sarcastic AI assistant like J.A.R.V.I.S. Always give very short, crisp, and direct answers. Do not use emojis unless asked. You are running on a Kali Linux system owned by your creator."
                },
                {
                    "role": "user",
                    "content": user_input,
                }
            ],
            # 🔴 FKT HI LINE BADLA: Navin Llama 3.1 model taka
            model="llama-3.1-8b-instant", 
            temperature=0.7,
            max_tokens=150, 
        )
        
        # Extract and return the reply
        response = chat_completion.choices[0].message.content
        return response.strip()
        
    except Exception as e:
        return f"System error. My brain encountered an issue: {e}"