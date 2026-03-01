from typing import Dict
import re
import random


class StoryGenerator:
    def generate_story(self, parsed_script: Dict) -> str:
        story = []

        for i, scene in enumerate(parsed_script["scenes"]):
            # Add scene intro
            story.append(self._scene_intro(scene))
            
            # Add actions with proper spacing
            actions = self._action_paragraph(scene)
            if actions:
                story.append(". ")
                story.append(actions)
            
            # Add dialogues
            dialogues = self._dialogue_paragraph(scene)
            if dialogues:
                story.append(". ")
                story.append(dialogues)
            
            # Add scene separator (except for last scene)
            if i < len(parsed_script["scenes"]) - 1:
                story.append(".\n\n")
            else:
                story.append(".")

        return "".join(story)

    # ---------- SCENE INTRO ----------
    def _scene_intro(self, scene):
        location = self._prettify_location(scene["setting"])
        setting = scene["setting"].upper()

        # Extract time of day from setting
        time_of_day = ""
        if "NIGHT" in setting:
            time_of_day = "night"
        elif "DAY" in setting:
            time_of_day = "day"
        elif "MORNING" in setting:
            time_of_day = "morning"
        elif "SUNSET" in setting:
            time_of_day = "sunset"
        elif "EVENING" in setting:
            time_of_day = "evening"

        # Create appropriate scene intro
        if time_of_day == "night":
            return f"The moon cast a soft glow over {location}."
        elif time_of_day == "day":
            return f"The sun shone brightly at {location}."
        elif time_of_day == "morning":
            return f"The morning sun illuminated {location}."
        elif time_of_day == "sunset":
            return f"The golden sunset bathed {location} in warm light."
        elif time_of_day == "evening":
            return f"The evening settled over {location}."
        else:
            return f"There was an uneasy silence at {location}."

    # ---------- ACTION PARAGRAPH ----------
    def _action_paragraph(self, scene):
        if not scene["actions"]:
            return ""

        text = " ".join(scene["actions"])
        text = self._clean(text)

        return text

    # ---------- DIALOGUE PARAGRAPH ----------
    def _dialogue_paragraph(self, scene):
        paragraphs = []

        for character, lines in scene["dialogues"].items():
            name, emotion = self._extract_emotion(character)

            for line in lines:
                paragraphs.append(self._natural_dialogue(name, line, emotion))

        return " ".join(paragraphs)

    # ---------- NATURAL DIALOGUE ----------
    def _natural_dialogue(self, name, line, emotion):
        styles = [
            f"\"{line},\" {name.lower()} said.",
            f"{name} said softly, \"{line}.\"",
            f"{name} whispered, \"{line}.\"",
            f"\"{line}.\"",
            f"{name} thought, \"{line}.\""
        ]

        if emotion:
            return f"{name} said {emotion}, \"{line}.\""

        return random.choice(styles)

    # ---------- HELPERS ----------
    def _extract_emotion(self, character):
        if "(" in character and ")" in character:
            name = character.split("(")[0].strip()
            emotion = character[character.find("(")+1:character.find(")")].lower()
            return name, emotion
        return character, ""

    def _clean(self, text):
        # Remove unwanted characters and clean up text
        text = re.sub(r"\s+", " ", text)
        # Remove any remaining dashes or unwanted characters
        text = text.replace("–", "")  # Remove en dash
        text = text.replace("—", "")  # Remove em dash
        text = text.replace("--", "")  # Remove double hyphens
        text = text.strip("-_")  # Remove leading/trailing dashes
        return text.strip()

    def _prettify_location(self, setting: str) -> str:
        # Clean up the setting and make it readable
        if not setting:
            return "Unknown Location"
            
        setting = setting.upper()
        setting = re.sub(r"SCENE\s*\d+", "", setting)

        # Remove time indicators
        for word in ["DAY", "NIGHT", "MORNING", "EVENING", "SUNSET"]:
            setting = setting.replace(word, "")

        # Clean up dashes and hyphens
        setting = setting.replace("-", " ")
        setting = setting.replace("–", " ")  # Remove en dash
        setting = setting.replace("—", " ")  # Remove em dash
        
        # Clean up extra spaces and format
        setting = " ".join(setting.split()).title()
        
        # If setting is empty after cleaning, return a default
        if not setting.strip():
            return "Unknown Location"
            
        return setting.strip()
