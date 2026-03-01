from translator import StoryTranslator

# Test the translation
translator = StoryTranslator()

# Test English text
english_text = "The sun was shining brightly at the waterfall. A massive waterfall roars down the mountains. The sound is thunderous."

print("Original English text:")
print(english_text)
print("\n" + "="*50 + "\n")

# Test Telugu translation
telugu_text = translator.translate(english_text, "te")
print("Telugu translation:")
print(telugu_text)
print("\n" + "="*50 + "\n")

# Test Kannada for comparison
kannada_text = translator.translate(english_text, "kn")
print("Kannada translation:")
print(kannada_text)
