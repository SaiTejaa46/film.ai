from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Check API key
api_key = os.getenv('OPENAI_API_KEY')
print(f"API Key loaded: {bool(api_key)}")
if api_key:
    print(f"API Key starts with: {api_key[:20]}...")
    print(f"API Key ends with: ...{api_key[-10:]}")
else:
    print("No API key found")

# Check provider
provider = os.getenv('API_PROVIDER', 'openai')
print(f"Provider: {provider}")
