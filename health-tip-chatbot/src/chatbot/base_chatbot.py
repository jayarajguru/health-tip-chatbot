"""Base chatbot functionality"""

from src.voice.speech_recognition import SpeechRecognizer
from src.voice.text_to_speech import TextToSpeech
from src.web.search_engine import HealthSearchEngine
from src.web.web_scraper import HealthWebScraper
from src.web.trusted_sources import TrustedSources
from src.utils.helpers import is_health_related, clean_user_input
from src.utils.logger import get_logger
import webbrowser
import time

logger = get_logger(__name__)

class BaseHealthChatbot:
    def __init__(self):
        logger.info("Initializing Base Health Chatbot...")
        self.speech_recognizer = SpeechRecognizer()
        self.text_to_speech = TextToSpeech()
        self.search_engine = HealthSearchEngine()
        self.web_scraper = HealthWebScraper()
        self.trusted_sources = TrustedSources()
        self.conversation_history = []
        
        logger.info("Base Health Chatbot initialized successfully")
    
    def start(self):
        """Start the chatbot"""
        self.text_to_speech.speak(
            "Health Tip Chatbot initialized. Voice engine test successful."
        )
        self.text_to_speech.speak(
            "I'm ready to help you with health tips. You can ask me about health topics or say 'open WHO', 'open CDC', etc."
        )
        
        self._main_loop()
    
    def _main_loop(self):
        """Main interaction loop"""
        running = True
        while running:
            try:
                command = self.speech_recognizer.listen()
                
                if command:
                    running = self._process_command(command)
                else:
                    self.text_to_speech.speak("Please try speaking again.")
                
                time.sleep(1)
                
            except KeyboardInterrupt:
                self.text_to_speech.speak("Goodbye! Take care of your health!")
                break
            except Exception as e:
                logger.error(f"Main loop error: {e}")
                self.text_to_speech.speak("An error occurred. Let's continue.")
    
    def _process_command(self, command):
        """Process user command"""
        command = clean_user_input(command)
        
        # Check for website opening commands
        website_url = self.trusted_sources.get_website_url(command)
        if website_url:
            self.text_to_speech.speak(f"Opening website")
            webbrowser.open(website_url)
            return True
        
        # Handle greetings
        if any(greeting in command for greeting in ['hello', 'hi', 'hey']):
            self.text_to_speech.speak(
                "Hello! I'm your health assistant. How can I help you with health tips today?"
            )
            return True
        
        # Handle health queries
        if is_health_related(command):
            self._handle_health_query(command)
            return True
        
        # Handle exit commands
        if any(exit_cmd in command for exit_cmd in ['exit', 'quit', 'bye', 'goodbye']):
            self.text_to_speech.speak("Goodbye! Stay healthy!")
            return False
        
        # Default response
        self.text_to_speech.speak(
            "I'm designed to provide health tips and information. Please ask me about health-related topics."
        )
        return True
    
    def _handle_health_query(self, query):
        """Handle health-related queries"""
        self.text_to_speech.speak(f"Searching for information about {query}")
        
        urls = self.search_engine.search_health_info(query)
        
        if not urls:
            self.text_to_speech.speak(
                "Sorry, I couldn't find specific health information about that topic from trusted sources."
            )
            return
        
        for url in urls:
            content = self.web_scraper.extract_health_content(url)
            if content:
                self.text_to_speech.speak(f"Here's what I found: {content}")
                
                self.text_to_speech.speak(
                    "Would you like me to open the source website for more information?"
                )
                response = self.speech_recognizer.listen()
                
                if response and 'yes' in response:
                    webbrowser.open(url)
                return
        
        self.text_to_speech.speak(
            "I found some sources but couldn't extract clear information. Please try rephrasing your question."
        )
    
    def is_health_related(self, query):
        """Check if query is health-related"""
        return is_health_related(query)