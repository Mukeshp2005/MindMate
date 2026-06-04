import os
from dotenv import load_dotenv
import requests

load_dotenv()
api_key = os.environ.get("GOOGLE_API_KEY")

if not api_key:
    print("No API key")
    exit(1)

url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
response = requests.get(url)

if response.status_code == 200:
    models = response.json().get("models", [])
    for m in models:
        print(f"Model: {m.get('name')} | Supported methods: {m.get('supportedGenerationMethods')}")
else:
    print(f"Failed: {response.status_code} {response.text}")
