import os
import google.generativeai as genai
import sys

API_KEY = os.environ.get("GEMINI_API_KEY", "")
genai.configure(api_key=API_KEY)

try:
    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content("Say hello")
    print(f"API Check: {response.text.strip()}")
except Exception as e:
    print(f"API Check Failed: {e}")
    sys.exit(1)
