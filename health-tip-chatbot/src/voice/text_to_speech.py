"""Text-to-speech functionality using pyttsx3 - FINAL FIXED VERSION"""

import pyttsx3
from src.utils.logger import get_logger
import threading
import time

logger = get_logger(__name__)

class TextToSpeech:
    def __init__(self):
        logger.info("✅ TextToSpeech initialized - READY FOR MULTIPLE SPEECHES")
    
    def speak(self, text):
        """Convert text to speech - FRESH ENGINE EVERY TIME"""
        if not text:
            logger.warning("❌ No text to speak")
            return False
            
        try:
            # Clean text first
            clean_text = self.clean_speech_text(text)
            if not clean_text:
                logger.warning("❌ No clean text after cleaning")
                return False
                
            logger.info(f"🔊 SPEAKING: {clean_text[:80]}...")
            
            # Create COMPLETELY FRESH engine for EVERY speech
            engine = None
            try:
                # Initialize fresh engine
                engine = pyttsx3.init()
                
                # Simple configuration - don't overcomplicate
                engine.setProperty('rate', 170)
                engine.setProperty('volume', 0.9)
                
                # Speak the text
                engine.say(clean_text)
                engine.runAndWait()
                
                logger.info("✅✅✅ SPEECH SUCCESSFUL! ✅✅✅")
                return True
                
            except RuntimeError as e:
                if "run loop already started" in str(e):
                    logger.warning("🔄 Engine busy, trying fresh approach...")
                    time.sleep(0.3)
                    return self._speak_with_fresh_engine(clean_text)
                else:
                    logger.error(f"❌ RuntimeError: {e}")
                    return False
            except Exception as e:
                logger.error(f"❌ Engine error: {e}")
                return False
            finally:
                # CRITICAL: Always cleanup
                if engine:
                    try:
                        engine.stop()
                        del engine
                    except:
                        pass
                    
        except Exception as e:
            logger.error(f"❌ General speech error: {e}")
            return False
    
    def _speak_with_fresh_engine(self, text):
        """Alternative method with fresh engine"""
        try:
            time.sleep(0.3)
            
            # Fresh engine
            engine = pyttsx3.init()
            engine.setProperty('rate', 170)
            engine.setProperty('volume', 0.9)
            
            engine.say(text)
            engine.runAndWait()
            
            # Cleanup
            engine.stop()
            
            logger.info("✅ Fresh engine speech successful!")
            return True
            
        except Exception as e:
            logger.error(f"❌ Fresh engine failed: {e}")
            return False
    
    def clean_speech_text(self, text):
        """Clean text for speech - SIMPLE VERSION"""
        import re
        
        if not text:
            return "I have health information for you."
        
        # Simple cleaning - remove obvious non-speech elements
        text = re.sub(r'[*#`\[\]]', '', text)  # Remove markdown
        text = re.sub(r'http\S+', '', text)    # Remove URLs
        text = re.sub(r'\n+', '. ', text)      # Replace newlines
        text = re.sub(r'\s+', ' ', text)       # Remove extra spaces
        
        # Remove emojis and special characters
        text = re.sub(r'[🤕🌡️😷🤧🦠🚨📞🚑💡🔍💻📚❌🤔👋🌐🏥🔬💊📚🏛️🔴🎤🛑⏹️]', '', text)
        
        # Make it shorter
        if len(text) > 200:
            text = text[:200] + "..."
        
        text = text.strip()
        
        # If empty after cleaning, provide default
        if not text:
            return "Here is the health information you requested."
        
        return text
    
    def stop(self):
        """Stop speech - not needed with fresh engines"""
        pass

# Global instance
tts = TextToSpeech()