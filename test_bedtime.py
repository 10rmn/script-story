import requests

# Test bedtime mode specifically
url = "http://127.0.0.1:5000/generate"

# Simple test script
script_content = "The sun was shining brightly at waterfall. A massive waterfall roars down the mountains."

files = {"script": ("bedtime_test.txt", script_content, "text/plain")}
data = {"language": "te", "bedtime_mode": "on"}  # Test with bedtime mode ON

try:
    response = requests.post(url, files=files, data=data)
    result = response.json()
    
    print("=== BEDTIME MODE TEST ===")
    print("Status:", response.status_code)
    print("Language:", result.get("language"))
    print("Bedtime Mode:", "ON" if result.get("audio_path", "").find("bedtime_") != -1 else "OFF")
    print("Audio Path:", result.get("audio_path"))
    print("\nTranslated Story (Telugu - Bedtime Mode):")
    print(result.get("story_text", "No story text"))
    
except Exception as e:
    print("Error:", e)
