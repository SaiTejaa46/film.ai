import requests
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv('OPENAI_API_KEY')
print(f"Testing available models with API key: {api_key[:20]}...")

# Test different models
models_to_test = ["gpt-3.5-turbo", "gpt-3.5-turbo-16k", "gpt-4", "gpt-4-turbo-preview", "gpt-4o", "gpt-4o-mini"]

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
        response = requests.post("https://api.openai.com/v1/chat/completions", 
                               headers=headers, json=payload, timeout=10)
        print(f"Model {model}: Status {response.status_code}")
        if response.status_code == 200:
            print(f"  ✅ Works!")
            break
        else:
            print(f"  ❌ {response.text[:100]}")
    except Exception as e:
        print(f"  ❌ Exception: {e}")
