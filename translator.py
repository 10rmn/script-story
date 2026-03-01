"""
Story Translator Module
Translates generated stories into native languages for children
"""

from googletrans import Translator
from gtts import gTTS
import os
import uuid
from typing import Optional


class StoryTranslator:
    """Translates stories into native languages and generates audio"""
    
    def __init__(self):
        self.translator = Translator()
        self.audio_dir = "static/audio"
        
        # Create audio directory if it doesn't exist
        if not os.path.exists(self.audio_dir):
            os.makedirs(self.audio_dir)
    
    def translate(self, text: str, target_lang: str) -> str:
        """
        Translate text to target language
        
        Args:
            text: Text to translate
            target_lang: Target language code (e.g., 'kn', 'te', 'hi', 'ta')
            
        Returns:
            Translated text
        """
        try:
            if target_lang == 'en':
                return text
            
            # Split text into smaller chunks for better reliability
            chunks = self._split_text(text, 500)  # 500 character chunks
            translated_chunks = []
            
            for chunk in chunks:
                try:
                    translated = self.translator.translate(chunk, dest=target_lang)
                    translated_chunks.append(translated.text)
                except Exception as e:
                    print(f"Translation error for chunk: {e}")
                    # If translation fails, keep original chunk
                    translated_chunks.append(chunk)
            
            return ' '.join(translated_chunks)
            
        except Exception as e:
            print(f"Translation error: {e}")
            return text  # Return original text if translation fails
    
    def _split_text(self, text: str, max_length: int = 500) -> list:
        """
        Split text into smaller chunks for translation
        
        Args:
            text: Text to split
            max_length: Maximum length of each chunk
            
        Returns:
            List of text chunks
        """
        if len(text) <= max_length:
            return [text]
        
        chunks = []
        sentences = text.split('. ')
        current_chunk = ''
        
        for sentence in sentences:
            if len(current_chunk + sentence) <= max_length:
                current_chunk += sentence + '. '
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence + '. '
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks
    
    def generate_audio(self, text: str, lang: str, bedtime_mode: bool = False) -> Optional[str]:
        """
        Generate audio file from text
        
        Args:
            text: Text to convert to speech
            lang: Language code
            bedtime_mode: If True, uses slower speech for bedtime stories
            
        Returns:
            Path to generated audio file or None if failed
        """
        try:
            # Generate unique filename
            mode_prefix = "bedtime_" if bedtime_mode else "story_"
            filename = f"{mode_prefix}{uuid.uuid4().hex[:8]}.mp3"
            filepath = os.path.join(self.audio_dir, filename)
            
            # Generate speech with bedtime mode settings
            if bedtime_mode:
                tts = gTTS(text=text, lang=lang, slow=True)  # Slower for bedtime
            else:
                tts = gTTS(text=text, lang=lang, slow=False)  # Normal speed
            
            tts.save(filepath)
            
            return filepath
        except Exception as e:
            print(f"Audio generation error: {e}")
            return None
    
    def get_supported_languages(self) -> dict:
        """
        Get list of supported languages
        
        Returns:
            Dictionary of language names and their codes
        """
        return {
            "English": "en",
            "Kannada": "kn", 
            "Telugu": "te",
            "Hindi": "hi",
            "Tamil": "ta",
            "Malayalam": "ml",
            "Bengali": "bn",
            "Gujarati": "gu",
            "Marathi": "mr",
            "Punjabi": "pa",
            "Urdu": "ur"
        }
    
    def cleanup_old_audio(self, max_files: int = 50):
        """
        Clean up old audio files to prevent storage buildup
        
        Args:
            max_files: Maximum number of audio files to keep
        """
        try:
            if os.path.exists(self.audio_dir):
                files = [f for f in os.listdir(self.audio_dir) if f.endswith('.mp3')]
                if len(files) > max_files:
                    # Sort by creation time and delete oldest
                    files.sort(key=lambda x: os.path.getctime(os.path.join(self.audio_dir, x)))
                    for old_file in files[:-max_files]:
                        os.remove(os.path.join(self.audio_dir, old_file))
        except Exception as e:
            print(f"Cleanup error: {e}")
