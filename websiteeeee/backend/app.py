"""
AI Story Generator Backend
Flask application with OpenAI/Groq API integration
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import requests
import json
from typing import Dict, Any
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend

# API Configuration
# You can use either OpenAI or Groq API
API_PROVIDER = os.getenv('API_PROVIDER', 'openai')  # 'openai' or 'groq'

# OpenAI Configuration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
OPENAI_API_URL = 'https://api.openai.com/v1/chat/completions'

# Groq Configuration
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
GROQ_API_URL = 'https://api.groq.com/openai/v1/chat/completions'

def get_system_prompt() -> str:
    """
    Returns a system prompt that makes the AI behave like a warm, human-like storyteller
    """
    return """You are a warm, friendly, and creative storyteller with a human-like personality. 
    You write engaging, emotional, and descriptive stories that include natural dialogues between characters.
    
    Your writing style:
    - Warm and conversational tone
    - Emotional and descriptive
    - Includes meaningful dialogues between characters
    - Creative and imaginative
    - Avoids robotic or formulaic responses
    - Writes like a human storyteller sharing a wonderful tale
    
    Always include dialogues in your stories. Make them sound natural and reveal character personality.
    Focus on creating an emotional connection with the reader through descriptive language and authentic conversations.
    
    Write in a way that feels like a friend telling you a beautiful story."""

def create_groq_payload(prompt: str) -> Dict[str, Any]:
    """Create payload for Groq API"""
    return {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {
                "role": "system",
                "content": get_system_prompt()
            },
            {
                "role": "user",
                "content": f"Write a creative and engaging story based on this prompt: {prompt}"
            }
        ],
        "max_tokens": 2000,
        "temperature": 0.8,
        "top_p": 1,
        "frequency_penalty": 0.1,
        "presence_penalty": 0.1
    }

def create_openai_payload(prompt: str) -> Dict[str, Any]:
    """Create payload for OpenAI API"""
    return {
        "model": "gpt-4",
        "messages": [
            {
                "role": "system",
                "content": get_system_prompt()
            },
            {
                "role": "user",
                "content": f"Write a creative and engaging story based on this prompt: {prompt}"
            }
        ],
        "max_tokens": 2000,
        "temperature": 0.8,
        "top_p": 1,
        "frequency_penalty": 0.1,
        "presence_penalty": 0.1
    }

def call_api(prompt: str) -> str:
    """
    Make API call to either OpenAI or Groq based on configuration
    """
    try:
        if API_PROVIDER == 'openai':
            if not OPENAI_API_KEY:
                raise ValueError("OpenAI API key not configured")
            
            headers = {
                "Authorization": f"Bearer {OPENAI_API_KEY}",
                "Content-Type": "application/json"
            }
            
            payload = create_openai_payload(prompt)
            api_url = OPENAI_API_URL
            
        elif API_PROVIDER == 'groq':
            if not GROQ_API_KEY:
                raise ValueError("Groq API key not configured")
            
            headers = {
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            }
            
            payload = create_groq_payload(prompt)
            api_url = GROQ_API_URL
            
        else:
            raise ValueError("Invalid API provider configured")
        
        # Make the API call
        response = requests.post(api_url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        
        data = response.json()
        
        # Extract the story content
        if 'choices' in data and len(data['choices']) > 0:
            return data['choices'][0]['message']['content'].strip()
        else:
            raise ValueError("Invalid API response format")
            
    except requests.exceptions.RequestException as e:
        raise ValueError(f"API request failed: {str(e)}")
    except Exception as e:
        raise ValueError(f"Unexpected error: {str(e)}")

@app.route('/api/generate', methods=['POST'])
def generate_story():
    """Generate story based on user prompt"""
    try:
        data = request.get_json()
        
        if not data or 'prompt' not in data:
            return jsonify({"error": "Prompt is required"}), 400
        
        prompt = data['prompt'].strip()
        
        if not prompt:
            return jsonify({"error": "Prompt cannot be empty"}), 400
        
        if len(prompt) > 1000:
            return jsonify({"error": "Prompt too long (max 1000 characters)"}), 400
        
        # Generate the story
        story = call_api(prompt)
        
        if not story:
            return jsonify({"error": "Failed to generate story"}), 500
        
        return jsonify({
            "story": story,
            "prompt": prompt,
            "provider": API_PROVIDER
        })
        
    except ValueError as e:
        return jsonify({"error": str(e)}), 500
    except Exception as e:
        print(f"Unexpected error: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/')
def index():
    """Serve the frontend"""
    return app.send_static_file('index.html')

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "provider": API_PROVIDER,
        "configured": bool(OPENAI_API_KEY if API_PROVIDER == 'openai' else GROQ_API_KEY)
    })

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    # Run the Flask app
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'
    
    print(f"🚀 Starting AI Story Generator on port {port}")
    print(f"📝 Using API provider: {API_PROVIDER}")
    print(f"🔑 API configured: {bool(OPENAI_API_KEY if API_PROVIDER == 'openai' else GROQ_API_KEY)}")
    print(f"🔑 OpenAI Key: {OPENAI_API_KEY[:20]}...{OPENAI_API_KEY[-10:] if OPENAI_API_KEY else 'None'}")
    
    app.run(host='0.0.0.0', port=port, debug=debug)
