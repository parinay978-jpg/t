# list_models.py
from google import generativeai as genai
import os
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ GEMINI_API_KEY not found. Please add it to your .env file.")
    exit(1)

# Configure API
genai.configure(api_key=api_key)

# List available models
try:
    models = genai.list_models()
    if not models:
        print("❌ No models found for this API key.")
        exit(1)

    print("Models available to your API key:\n")
    for m in models:
        print(f"Name: {m.name}")
        print(f"Supported methods: {getattr(m, 'supported_methods', [])}")
        print("-" * 40)

except Exception as e:
    print(f"❌ Error fetching models: {e}")
