from script_parser import ScriptParser
from story_generator import StoryGenerator

# Test the improved parser
parser = ScriptParser()
generator = StoryGenerator()

# Read the test script
with open("test_clean_script.txt", "r", encoding="utf-8") as f:
    script_content = f.read()

# Parse and generate story
parsed_script = parser.parse_from_string(script_content)
story = generator.generate_story(parsed_script)

print("=== CLEANED STORY OUTPUT ===")
print(story)
print("\n" + "="*50 + "\n")

# Check for unwanted hyphens
if "–" in story or "--" in story:
    print("❌ Still contains unwanted hyphens!")
else:
    print("✅ Story is clean - no unwanted hyphens!")

print("\n=== PARSED SCENES ===")
for i, scene in enumerate(parsed_script["scenes"], 1):
    print(f"\nScene {i}:")
    print(f"Setting: {scene['setting']}")
    print(f"Characters: {scene['characters']}")
    print(f"Actions: {len(scene['actions'])} actions")
    print(f"Dialogues: {list(scene['dialogues'].keys())}")
