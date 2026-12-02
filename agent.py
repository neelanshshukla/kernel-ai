import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY")) // GROQ ke client ko initialize karte hain

def generate_code(user_prompt):

    system_prompt = (
        "You are Kernel, an expert AI coding assistant. "
        "Provide the code first, then a brief explanation. "
        "Use C++ by default unless the user specifies another language."
    )

    # GROQ ke server ko request bhejne ke liye chat completion create karte hain
    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        model="openai/gpt-oss-120b", 
    )

    # Response se generated code ko extract karte hain
    return chat_completion.choices[0].message.content