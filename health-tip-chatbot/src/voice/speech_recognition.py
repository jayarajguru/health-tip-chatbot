"""Enhanced speech recognition functionality"""

import speech_recognition as sr
import time
import threading
from src.utils.logger import get_logger

logger = get_logger(__name__)

class SpeechRecognizer:
    def __init__(self):
        self.is_listening = False
        self.last_command = ""
        try:
            self.recognizer = sr.Recognizer()
            # Try to initialize microphone, but handle if PyAudio is not available
            try:
                self.microphone = sr.Microphone()
                self.setup_microphone()
                self.microphone_available = True
                logger.info("Microphone initialized successfully")
            except (OSError, AttributeError) as e:
                logger.warning(f"Microphone not available: {e}")
                self.microphone_available = False
                self.microphone = None
            
            logger.info("Speech recognizer initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize speech recognizer: {e}")
            raise
    
    def setup_microphone(self):
        """Adjust microphone for ambient noise"""
        if not self.microphone_available:
            return
            
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            logger.info("Microphone setup completed")
        except Exception as e:
            logger.error(f"Microphone setup failed: {e}")
    
    def listen(self, retry_count=3):
        """Listen to user's voice input with retry mechanism"""
        if not self.microphone_available:
            print("Microphone not available. Please type your command:")
            return input("You: ").lower()
        
        for attempt in range(retry_count):
            try:
                with self.microphone as source:
                    print("Listening...")
                    logger.info("Listening...")
                    audio = self.recognizer.listen(
                        source, 
                        timeout=10, 
                        phrase_time_limit=10
                    )
                
                print("Processing...")
                logger.info("Processing speech...")
                text = self.recognizer.recognize_google(audio)
                print(f"You said: {text}")
                logger.info(f"Recognized text: {text}")
                self.last_command = text.lower()
                return self.last_command
                
            except sr.WaitTimeoutError:
                logger.warning(f"Listen timeout (attempt {attempt + 1})")
                if attempt < retry_count - 1:
                    print("I didn't hear anything. Please speak again.")
                    continue
            except sr.UnknownValueError:
                logger.warning(f"Speech not understood (attempt {attempt + 1})")
                if attempt < retry_count - 1:
                    print("Sorry, I didn't understand that. Please repeat.")
                    continue
            except sr.RequestError as e:
                logger.error(f"Speech recognition error: {e}")
                if attempt < retry_count - 1:
                    print("There was an error with the speech service. Please try again.")
                    continue
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                if attempt < retry_count - 1:
                    print("An error occurred. Please try speaking again.")
                    continue
        
        print("Unable to process voice input. Please try again later.")
        return None
    
    def start_continuous_listening(self, callback):
        """Start continuous listening in a separate thread"""
        if not self.microphone_available:
            logger.warning("Continuous listening not available - no microphone")
            return
        
        def listen_loop():
            self.is_listening = True
            while self.is_listening:
                try:
                    command = self.listen()
                    if command and callback:
                        callback(command)
                except Exception as e:
                    logger.error(f"Error in continuous listening: {e}")
                    time.sleep(1)
        
        thread = threading.Thread(target=listen_loop, daemon=True)
        thread.start()
        return thread
    
    def stop_continuous_listening(self):
        """Stop continuous listening"""
        self.is_listening = False
    
    def get_last_command(self):
        """Get the last recognized command"""
        return self.last_command