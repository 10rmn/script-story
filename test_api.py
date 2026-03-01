import requests
import os

# Test the full API flow
url = "http://127.0.0.1:5000/generate"

# Read the test script
with open("test_telugu_script.txt", "r", encoding="utf-8") as f:
    script_content = f.read()

# Test Telugu translation
files = {"script": ("test_script.txt", script_content, "text/plain")}
data = {"language": "te", "bedtime_mode": "off"}

try:
    response = requests.post(url, files=files, data=data)
    result = response.json()
    
    print("API Response Status:", response.status_code)
    print("Language:", result.get("language"))
    print("Audio Path:", result.get("audio_path"))
    print("\n" + "="*50 + "\n")
    print("Translated Story (Telugu):")
    print(result.get("story_text", "No story text"))
    print("\n" + "="*50 + "\n")
    
except Exception as e:
    print("Error:", e)
