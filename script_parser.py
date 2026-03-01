from typing import Dict, List


class ScriptParser:
    def parse_from_string(self, content: str) -> Dict:
        scenes = self._split_into_scenes(content)
        parsed_scenes = []

        for scene in scenes:
            parsed_scenes.append({
                "setting": self._extract_setting(scene),
                "characters": self._extract_characters(scene),
                "actions": self._extract_actions(scene),
                "dialogues": self._extract_dialogues(scene)
            })

        return {"scenes": parsed_scenes}

    # ---------- SCENE SPLIT ----------
    def _split_into_scenes(self, content: str) -> List[str]:
        scenes = []
        current = []

        for line in content.split("\n"):
            line = line.strip()
            if line.upper().startswith("SCENE"):
                if current:
                    scenes.append("\n".join(current))
                    current = []
            current.append(line)

        if current:
            scenes.append("\n".join(current))

        return scenes

    # ---------- SETTING ----------
    def _extract_setting(self, scene: str) -> str:
        for line in scene.split("\n"):
            if line.upper().startswith("SCENE"):
                # Clean up the scene setting format
                setting = line
                # Remove extra hyphens and clean format
                setting = setting.replace("–", "-")  # Normalize dashes
                setting = setting.replace("--", "-")  # Remove double dashes
                # Extract just the location part
                if "-" in setting:
                    parts = setting.split("-")
                    if len(parts) >= 2:
                        # Get the middle part (location)
                        location = parts[1].strip()
                        # Clean up any remaining dashes
                        location = location.replace("-", "").strip()
                        return f"Scene at {location}"
                return setting
        return "Unknown Location"

    # ---------- CHARACTERS ----------
    def _extract_characters(self, scene: str) -> List[str]:
        characters = set()

        for line in scene.split("\n"):
            line = line.strip()
            if ":" in line and not line.upper().startswith("ACTION"):
                name = line.split(":")[0]
                name = name.split("(")[0].strip()
                if name.isupper():
                    characters.add(name)

        return list(characters)

    # ---------- DIALOGUES ----------
    def _extract_dialogues(self, scene: str) -> Dict[str, List[str]]:
        dialogues = {}
        current_speaker = None

        for line in scene.split("\n"):
            line = line.strip()
            if not line:
                continue

            # Speaker line
            if (
                ":" in line
                and line.split(":")[0].isupper()
                and not line.upper().startswith("ACTION")
            ):
                current_speaker = line.split(":")[0].strip()
                dialogues.setdefault(current_speaker, [])
                continue

            # Ignore speaker-only markers
            if line.endswith(":"):
                continue

            # Dialogue text (block narration)
            if current_speaker:
                if line.isupper():
                    continue
                dialogues[current_speaker].append(line)

        return dialogues

    # ---------- ACTIONS ----------
    def _extract_actions(self, scene: str) -> List[str]:
        actions = []

        for line in scene.split("\n"):
            line = line.strip()
            if not line:
                continue

            if line.upper().startswith("ACTION"):
                text = (
                    line.replace("ACTION", "")
                        .replace("said,", "")
                        .replace('"', "")
                        .replace(":", "")
                        .strip()
                )
                # Clean up the action text
                text = self._clean_text(text)
                if text:
                    actions.append(text)

            elif (
                not line.upper().startswith("SCENE")
                and not line.upper().startswith("ACTION")
                and ":" not in line
                and not line.isupper()  # Skip character names
            ):
                # Clean up regular action lines
                cleaned_line = self._clean_text(line)
                if cleaned_line:
                    actions.append(cleaned_line)

        return actions
    
    def _clean_text(self, text: str) -> str:
        """Clean text by removing unwanted characters and formatting"""
        if not text:
            return ""
        
        # Remove unwanted dashes and hyphens
        text = text.replace("–", "")  # Remove en dash
        text = text.replace("—", "")  # Remove em dash
        text = text.replace("--", "")  # Remove double hyphens
        
        # Remove leading/trailing dashes
        text = text.strip("-_")
        
        # Clean up multiple spaces
        text = " ".join(text.split())
        
        # Remove quotes around text
        if text.startswith('"') and text.endswith('"'):
            text = text[1:-1]
        
        return text.strip()
