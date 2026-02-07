import requests
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv('GROQ_API_KEY')
print(f"Testing Groq models with API key: {api_key[:20]}...")

# Test different Groq models
models_to_test = [
    "llama-3.1-8b-instant", 
    "llama-3.1-70b-versatile", 
    "llama-3.2-1b-preview",
    "llama-3.2-3b-preview",
    "gemma2-9b-it"
]

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

for model in models_to_test:
    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": "Say hello"
            }
        ],
        "max_tokens": 5
    }
    
    try:
        response = requests.post("https://api.groq.com/openai/v1/chat/completions", 
                               headers=headers, json=payload, timeout=10)
        print(f"Model {model}: Status {response.status_code}")
        if response.status_code == 200:
            print(f"  ✅ Works!")
            break
        else:
            print(f"  ❌ {response.text[:100]}")
    except Exception as e:
        print(f"  ❌ Exception: {e}")
