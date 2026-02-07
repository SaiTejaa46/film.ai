#!/usr/bin/env python3
"""
Development server runner for AI Story Generator
"""

import os
import sys
from app import app

def main():
    """Main function to run the Flask app"""
    # Load environment variables
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'
    
    print("🚀 AI Story Generator Backend Server")
    print("=" * 40)
    print(f"📍 Port: {port}")
    print(f"🐛 Debug: {debug}")
    print(f"🌐 Environment: {'Development' if debug else 'Production'}")
    print("=" * 40)
    
    # Check API configuration
    api_provider = os.getenv('API_PROVIDER', 'openai')
    if api_provider == 'openai':
        api_key = os.getenv('OPENAI_API_KEY')
        print(f"🤖 API Provider: OpenAI")
        print(f"🔑 API Key: {'✅ Configured' if api_key else '❌ Missing'}")
    elif api_provider == 'groq':
        api_key = os.getenv('GROQ_API_KEY')
        print(f"🤖 API Provider: Groq")
        print(f"🔑 API Key: {'✅ Configured' if api_key else '❌ Missing'}")
    
    print("=" * 40)
    print("🌐 Server starting...")
    print(f"📍 URL: http://localhost:{port}")
    print("⏹️  Press Ctrl+C to stop")
    print("=" * 40)
    
    try:
        app.run(host='0.0.0.0', port=port, debug=debug)
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
