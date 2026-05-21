"""Enhanced chatbot with additional features"""

from src.chatbot.base_chatbot import BaseHealthChatbot
from src.utils.logger import get_logger
import json
import datetime
from pathlib import Path
import webbrowser
import threading

logger = get_logger(__name__)

class EnhancedHealthChatbot(BaseHealthChatbot):
    def __init__(self):
        super().__init__()
        self.health_log = []
        self.common_health_issues = self._load_common_symptoms()
        self.emergency_contacts = self._load_emergency_contacts()
        logger.info("Enhanced Health Chatbot initialized")
    
    def _load_common_symptoms(self):
        """Load common symptoms and treatments"""
        try:
            symptoms_file = Path(__file__).parent.parent / "data" / "common_symptoms.json"
            if symptoms_file.exists():
                with open(symptoms_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            logger.error(f"Error loading symptoms: {e}")
        
        return self._get_default_symptoms()
    
    def _load_emergency_contacts(self):
        """Load emergency contact information"""
        try:
            contacts_file = Path(__file__).parent.parent / "data" / "emergency_contacts.json"
            if contacts_file.exists():
                with open(contacts_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            logger.error(f"Error loading contacts: {e}")
        
        return self._get_default_contacts()
    
    def _get_default_symptoms(self):
        """Default common health issues"""
        return {
            "headache": """
🤕 **Headache Relief:**
• Rest in quiet, dark room
• Apply cool compress to forehead
• Drink plenty of water
• Massage temples gently
• Avoid screens and bright lights
• Consider over-the-counter pain relief

💡 See doctor if: severe pain, vision changes, or persistent headaches
            """,
            "fever": """
🌡️ **Fever Care:**
• Rest and hydrate well
• Use fever reducers as directed
• Apply cool compresses
• Wear light clothing
• Take lukewarm baths if needed
• Monitor temperature regularly

💡 Seek help if: fever over 103°F, lasts 3+ days, or with stiff neck
            """,
            "cold": """
😷 **Cold Relief:**
• Get plenty of rest
• Drink warm fluids like tea or broth
• Use humidifier for congestion
• Gargle salt water for sore throat
• Use saline nasal spray
• Take over-the-counter cold medications

💡 Most colds resolve in 7-10 days naturally
            """,
            "cough": """
🤧 **Cough Relief:**
• Drink warm tea with honey
• Use cough drops or lozenges
• Try steam inhalation
• Use humidifier at night
• Avoid irritants like smoke
• Elevate head while sleeping

💡 See doctor if: lasts 3+ weeks, breathing trouble, or chest pain
            """,
            "sore throat": """
🦠 **Sore Throat Care:**
• Gargle with warm salt water
• Drink warm tea with honey
• Use throat lozenges
• Stay hydrated
• Use a humidifier
• Avoid acidic or spicy foods

💡 Medical care if: severe pain, difficulty swallowing, or lasts week+
            """
        }
    
    def _get_default_contacts(self):
        """Default emergency contacts"""
        return {
            "emergency": "911",
            "poison_control": "1-800-222-1222", 
            "mental_health": "988",
            "crisis_text_line": "Text HOME to 741741"
        }
    
    def get_quick_tip(self, symptom):
        """Provide quick tips for common health issues"""
        symptom = symptom.lower()
        for key, tip in self.common_health_issues.items():
            if key in symptom:
                return tip.strip()
        return None
    
    def provide_emergency_advice(self):
        """Provide emergency health advice"""
        emergency_info = """
🚨 **MEDICAL EMERGENCY PROTOCOL** 🚨

1. **CALL LOCAL EMERGENCY NUMBER** (911) immediately
2. **DO NOT DRIVE YOURSELF** to hospital
3. **STAY CALM** and follow operator instructions
4. **HAVE READY:** medical history, medications, allergies

📞 **Emergency Contacts:**
• General Emergency: 911
• Poison Control: 1-800-222-1222
• Mental Health Crisis: 988
• Crisis Text Line: Text HOME to 741741

🚑 **While Waiting for Help:**
• Keep person calm and comfortable
• Do not give food or drink
• Have medication list ready
• Note symptoms and when they started
        """
        return emergency_info
    
    def get_health_tips(self, topic="general health"):
        """Get health tips for a specific topic"""
        health_tips = {
            "general health": [
                "💧 Drink 8+ glasses of water daily",
                "😴 Get 7-9 hours of quality sleep nightly", 
                "🏃 Exercise 30+ minutes most days",
                "🥗 Eat colorful fruits and vegetables",
                "🚭 Avoid smoking and limit alcohol",
                "🧘 Practice stress management daily",
                "🩺 Get regular health check-ups"
            ],
            "nutrition": [
                "🌈 Eat rainbow of colorful produce",
                "🌾 Choose whole grains over refined",
                "🚫 Limit processed and sugary foods",
                "🐟 Include lean proteins like fish",
                "🥛 Get adequate calcium and vitamin D",
                "🧈 Healthy fats in moderation",
                "🍽️ Practice portion control"
            ]
        }
        return health_tips.get(topic.lower(), ["💡 Stay healthy and consult healthcare providers for personalized advice."])
    
    def open_health_website(self, website_name):
        """Open official health websites"""
        website_urls = {
            "who": "https://www.who.int/",
            "cdc": "https://www.cdc.gov/", 
            "mayo clinic": "https://www.mayoclinic.org/",
            "webmd": "https://www.webmd.com/",
            "healthline": "https://www.healthline.com/",
            "nih": "https://www.nih.gov/"
        }
        
        if website_name.lower() in website_urls:
            url = website_urls[website_name.lower()]
            
            # Open in browser in a separate thread
            def open_browser():
                try:
                    webbrowser.open(url)
                    logger.info(f"Opened website: {url}")
                except Exception as e:
                    logger.error(f"Failed to open website: {e}")
            
            browser_thread = threading.Thread(target=open_browser, daemon=True)
            browser_thread.start()
            
            return f"🌐 **Opening {website_name.upper()} Website**\n\nI've opened the official {website_name.upper()} website in your browser.\n\n🔗 **URL:** {url}\n\nYou can now browse their extensive health resources and trusted medical information."
        else:
            return f"❌ Website '{website_name}' not found. Available: WHO, CDC, Mayo Clinic, WebMD, Healthline, NIH"
    
    def process_health_query(self, query):
        """Process health queries and return response"""
        query_lower = query.lower()
        
        # Check for quick tips first
        quick_tip = self.get_quick_tip(query)
        if quick_tip:
            return quick_tip
        
        # Check for emergency
        if 'emergency' in query_lower:
            return self.provide_emergency_advice()
        
        # Search for health information
        logger.info(f"Searching health information for: {query}")
        urls = self.search_engine.search_health_info(query)
        
        if urls and urls[0].startswith("QUICK_TIPS:"):
            return urls[0].replace("QUICK_TIPS:", "💡 **Health Information:**\n\n")
        
        if urls:
            logger.info(f"Found {len(urls)} URLs, scraping content...")
            for url in urls:
                if not url.startswith("QUICK_TIPS:"):
                    content = self.web_scraper.extract_health_content(url)
                    if content:
                        source_name = self._get_source_name(url)
                        return f"🔍 **Health Information from {source_name}:**\n\n{content}\n\n💻 *Source: {url}*"
            
            # If scraping failed but we have URLs
            source_names = [self._get_source_name(url) for url in urls[:2]]
            return f"📚 I found information from {', '.join(source_names)} but couldn't extract specific content.\n\n💡 Try asking about specific symptoms like: headache, fever, cold, cough, or sore throat."
        
        return "❌ I couldn't find specific health information about that topic from trusted sources.\n\n💡 Try asking about:\n• Common symptoms (headache, fever, cold)\n• Health conditions (diabetes, asthma, allergies)\n• Prevention tips\n• Or say 'open WHO' to browse official health websites"
    
    def _get_source_name(self, url):
        """Extract source name from URL"""
        if 'who.int' in url:
            return 'World Health Organization (WHO)'
        elif 'cdc.gov' in url:
            return 'Centers for Disease Control (CDC)'
        elif 'mayoclinic' in url:
            return 'Mayo Clinic'
        elif 'webmd.com' in url:
            return 'WebMD'
        elif 'healthline.com' in url:
            return 'Healthline'
        elif 'nih.gov' in url:
            return 'National Institutes of Health (NIH)'
        else:
            return 'Trusted Health Source'
    
    def _process_command(self, command):
        """Enhanced command processing"""
        command_lower = command.lower()
        
        # Check for website opening commands
        website_commands = {
            'open who': 'who',
            'open cdc': 'cdc',
            'open mayo clinic': 'mayo clinic', 
            'open webmd': 'webmd',
            'open healthline': 'healthline',
            'open nih': 'nih',
            'who website': 'who',
            'cdc website': 'cdc',
            'go to who': 'who',
            'go to cdc': 'cdc',
            'visit who': 'who',
            'visit cdc': 'cdc'
        }
        
        for cmd, website in website_commands.items():
            if cmd in command_lower:
                result = self.open_health_website(website)
                # Speak in separate thread
                def speak_result():
                    try:
                        self.text_to_speech.speak(f"Opening {website} website")
                    except Exception as e:
                        logger.warning(f"Could not speak website opening: {e}")
                speak_thread = threading.Thread(target=speak_result, daemon=True)
                speak_thread.start()
                return True
        
        # Check for emergency commands
        if 'emergency' in command_lower:
            emergency_advice = self.provide_emergency_advice()
            # Speak in separate thread
            def speak_emergency():
                try:
                    self.text_to_speech.speak("Emergency advice. Please listen carefully.")
                except Exception as e:
                    logger.warning(f"Could not speak emergency advice: {e}")
            speak_thread = threading.Thread(target=speak_emergency, daemon=True)
            speak_thread.start()
            return True
        
        # Check for quick health tips
        quick_tip = self.get_quick_tip(command)
        if quick_tip:
            # Speak in separate thread
            def speak_tip():
                try:
                    self.text_to_speech.speak("Here's a quick health tip for you")
                except Exception as e:
                    logger.warning(f"Could not speak health tip: {e}")
            speak_thread = threading.Thread(target=speak_tip, daemon=True)
            speak_thread.start()
            return True
        
        # Use parent class processing for other commands
        return super()._process_command(command)