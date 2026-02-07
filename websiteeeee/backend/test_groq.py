import requests
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv('GROQ_API_KEY')
print(f"Testing Groq with API key: {api_key[:20]}...")

# Test Groq API
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

payload = {
    "model": "mixtral-8x7b-32768",
    "messages": [
        {
            "role": "system",
            "content": "You are a warm, friendly storyteller who writes engaging stories with natural dialogues."
        },
        {
            "role": "user",
            "content": "Write a short story about a boy lost in a jungle"
        }
    ],
    "max_tokens": 100
}

try:
    response = requests.post("https://api.groq.com/openai/v1/chat/completions", 
                           headers=headers, json=payload, timeout=15)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Success! Story: {data['choices'][0]['message']['content'][:200]}...")
    else:
        print(f"Error: {response.text}")
except Exception as e:
    print(f"Exception: {e}")
