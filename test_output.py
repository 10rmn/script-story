from script_parser import ScriptParser
from story_generator import StoryGenerator

# Read the test script
with open('test_script_content.txt', 'r', encoding='utf-8') as f:
    script_content = f.read()

print('=== ORIGINAL SCRIPT ===')
print(script_content[:500] + '...' if len(script_content) > 500 else script_content)
print('\n' + '='*50 + '\n')

# Parse the script
parser = ScriptParser()
parsed = parser.parse_from_string(script_content)

print('=== PARSED SCRIPT STRUCTURE ===')
for i, scene in enumerate(parsed['scenes']):
    print(f'Scene {i+1}:')
    print(f'  Setting: {scene["setting"]}')
    print(f'  Characters: {scene["characters"]}')
    print(f'  Actions: {scene["actions"][:3]}...' if len(scene['actions']) > 3 else f'  Actions: {scene["actions"]}')
    print(f'  Dialogues: {list(scene["dialogues"].keys())}')
    print()

# Generate story
generator = StoryGenerator()
story = generator.generate_story(parsed)

print('=== GENERATED STORY ===')
print(story)
