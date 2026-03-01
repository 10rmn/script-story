from translator import StoryTranslator

# Test the translation
translator = StoryTranslator()

# Test English text
english_text = "The sun was shining brightly at the waterfall. A massive waterfall roars down the mountains. The sound is thunderous."

print("Original English text:")
print(english_text)
print("\n" + "="*50 + "\n")

# Test Kannada translation
kannada_text = translator.translate(english_text, "kn")
print("Kannada translation:")
print(kannada_text)
print("\n" + "="*50 + "\n")

# Test Hindi translation
hindi_text = translator.translate(english_text, "hi")
print("Hindi translation:")
print(hindi_text)
