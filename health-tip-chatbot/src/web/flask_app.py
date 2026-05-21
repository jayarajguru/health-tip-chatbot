"""Flask web interface for Health Tip Chatbot - FINAL FIXED VERSION"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from src.chatbot.enhanced_chatbot import EnhancedHealthChatbot
from src.utils.logger import get_logger
import os
import threading
import webbrowser
import time

logger = get_logger(__name__)

class FlaskHealthChatbot:
    def __init__(self):
        # Get the base directory
        self.base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        template_dir = os.path.join(self.base_dir, 'templates')
        
        self.app = Flask(__name__, template_folder=template_dir)
        CORS(self.app)
        self.chatbot = EnhancedHealthChatbot()
        self.setup_routes()
        self.conversation_history = []
    
    def setup_routes(self):
        """Setup Flask routes"""
        
        @self.app.route('/')
        def index():
            return render_template('index.html')
        
        @self.app.route('/api/chat', methods=['POST'])
        def chat():
            try:
                data = request.get_json()
                user_message = data.get('message', '')
                
                if not user_message:
                    return jsonify({'error': 'No message provided'}), 400
                
                logger.info(f"📨 User message: {user_message}")
                
                # Process the message
                response = self.process_user_message(user_message)
                
                # Add to conversation history
                self.conversation_history.append({
                    'user': user_message,
                    'assistant': response,
                    'timestamp': time.time()
                })
                
                # Speak the response
                self.speak_response(response)
                
                return jsonify({
                    'response': response,
                    'conversation_history': self.conversation_history[-10:]
                })
                
            except Exception as e:
                logger.error(f"Chat API error: {e}")
                return jsonify({'error': 'Internal server error'}), 500
        
        @self.app.route('/api/voice_command', methods=['POST'])
        def voice_command():
            try:
                data = request.get_json()
                voice_text = data.get('voice_text', '')
                
                if not voice_text:
                    return jsonify({'error': 'No voice text provided'}), 400
                
                logger.info(f"🎤 Voice command: {voice_text}")
                
                # Process voice command
                response = self.process_user_message(voice_text)
                
                # Add to conversation history
                self.conversation_history.append({
                    'user': f"🎤 {voice_text}",
                    'assistant': response,
                    'timestamp': time.time()
                })
                
                # Speak the response
                self.speak_response(response)
                
                return jsonify({
                    'response': response,
                    'processed_text': voice_text
                })
                
            except Exception as e:
                logger.error(f"Voice command API error: {e}")
                return jsonify({'error': 'Internal server error'}), 500
        
        @self.app.route('/api/open_website', methods=['POST'])
        def open_website():
            try:
                data = request.get_json()
                website = data.get('website', '').lower()
                
                website_urls = {
                    'who': 'https://www.who.int/',
                    'cdc': 'https://www.cdc.gov/',
                    'mayo clinic': 'https://www.mayoclinic.org/',
                    'webmd': 'https://www.webmd.com/',
                    'healthline': 'https://www.healthline.com/',
                    'nih': 'https://www.nih.gov/'
                }
                
                if website in website_urls:
                    url = website_urls[website]
                    # Open in browser
                    webbrowser.open(url)
                    
                    response_message = f"🌐 **Opening {website.upper()} Website**\n\nI've opened the official {website.upper()} website in your browser.\n\n🔗 **URL:** {url}\n\nYou can now browse their extensive health resources, medical information, and trusted health advice."
                    
                    # Add to conversation history
                    self.conversation_history.append({
                        'user': f"Open {website}",
                        'assistant': response_message,
                        'timestamp': time.time()
                    })
                    
                    # Speak confirmation
                    self.speak_response(f"Opening {website} website in your browser")
                    
                    return jsonify({
                        'success': True,
                        'message': response_message,
                        'url': url
                    })
                else:
                    return jsonify({
                        'success': False,
                        'message': f'Website "{website}" not found. Available: WHO, CDC, Mayo Clinic, WebMD, Healthline, NIH'
                    }), 400
                    
            except Exception as e:
                logger.error(f"Open website error: {e}")
                return jsonify({'error': 'Failed to open website'}), 500
        
        @self.app.route('/api/stop_speech', methods=['POST'])
        def stop_speech():
            """Stop any ongoing speech"""
            try:
                # This will be handled by fresh engines
                logger.info("🛑 Speech stop requested")
                return jsonify({'success': True, 'message': 'Speech stopped'})
            except Exception as e:
                logger.error(f"Stop speech error: {e}")
                return jsonify({'error': 'Failed to stop speech'}), 500
        
        @self.app.route('/api/conversation_history', methods=['GET'])
        def get_conversation_history():
            return jsonify({'conversation_history': self.conversation_history})
        
        @self.app.route('/api/health_tips', methods=['GET'])
        def get_health_tips():
            topic = request.args.get('topic', 'general health')
            tips = self.chatbot.get_health_tips(topic)
            return jsonify({'topic': topic, 'tips': tips})
        
        @self.app.route('/api/status', methods=['GET'])
        def get_status():
            return jsonify({
                'status': 'running',
                'name': 'Health Tip Chatbot',
                'version': '1.0.0',
                'features': ['voice_input', 'voice_output', 'web_search', 'website_opening', 'health_tips']
            })
    
    def speak_response(self, response):
        """Speak response - FINAL FIXED VERSION"""
        try:
            def speak():
                try:
                    # Clean text for speech
                    clean_text = self.clean_text_for_speech(response)
                    
                    if not clean_text:
                        logger.warning("❌ No clean text to speak")
                        return
                    
                    logger.info(f"🎯 SPEAKING RESPONSE: {clean_text[:60]}...")
                    
                    # Use the FIXED speech method
                    success = self.chatbot.text_to_speech.speak(clean_text)
                    
                    if success:
                        logger.info("✅✅✅ SPEECH WORKED FOR THIS RESPONSE! ✅✅✅")
                    else:
                        logger.error("❌❌❌ SPEECH FAILED FOR THIS RESPONSE ❌❌❌")
                        
                except Exception as e:
                    logger.error(f"❌ Speech thread error: {e}")
            
            # Start speech in separate thread - NO COMPLEX LOCKS
            speech_thread = threading.Thread(target=speak, daemon=True)
            speech_thread.start()
            logger.info("🎤 Speech thread started for this response")
            
        except Exception as e:
            logger.error(f"❌ Could not start speech thread: {e}")
    
    def clean_text_for_speech(self, text):
        """Clean text for speech - SIMPLE AND EFFECTIVE"""
        import re
        
        if not text:
            return "I have health information for you."
        
        # SIMPLE cleaning - remove only what breaks speech
        text = re.sub(r'[*#`\[\]]', '', text)  # Basic markdown
        text = re.sub(r'http\S+', '', text)    # URLs
        text = re.sub(r'\n+', '. ', text)      # Newlines to periods
        text = re.sub(r'\s+', ' ', text)       # Extra spaces
        
        # Remove common emojis
        text = re.sub(r'[🤕🌡️😷🤧🦠🚨📞🚑💡🔍💻📚❌🤔👋🌐🏥🔬💊🏛️]', '', text)
        
        # Reasonable length
        if len(text) > 250:
            text = text[:250] + "..."
        
        text = text.strip()
        
        # Fallback if empty
        if not text:
            return "Here is the health information you requested."
        
        return text
    
    def process_user_message(self, message):
        """Process user message and return response"""
        message_lower = message.lower()
        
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
            'mayo clinic website': 'mayo clinic',
            'webmd website': 'webmd',
            'healthline website': 'healthline',
            'nih website': 'nih',
            'go to who': 'who',
            'go to cdc': 'cdc',
            'visit who': 'who',
            'visit cdc': 'cdc'
        }
        
        for command, website in website_commands.items():
            if command in message_lower:
                result = self.chatbot.open_health_website(website)
                return result
        
        # Check for greetings
        if any(greeting in message_lower for greeting in ['hello', 'hi', 'hey']):
            return "👋 **Hello! I'm your Health Tip Chatbot**\n\nI can help you with:\n• 🎤 **Voice conversations** - Click voice button and speak immediately!\n• 🔍 **Health information** from WHO, CDC, Mayo Clinic\n• 💡 **Quick health tips** for common issues\n• 🌐 **Official websites** - Say 'open WHO' etc.\n• 🏥 **Trusted medical sources**\n\nTry saying: 'I have a headache' or 'Open WHO website'"
        
        # Check for exit commands
        if any(exit_cmd in message_lower for exit_cmd in ['exit', 'quit', 'bye', 'goodbye']):
            return "👋 **Goodbye! Stay healthy and take care!**\n\nRemember to consult healthcare professionals for medical advice."
        
        # Check for emergency
        if 'emergency' in message_lower:
            return "🚨 **MEDICAL EMERGENCY PROTOCOL** 🚨\n\n1. **CALL LOCAL EMERGENCY NUMBER** (911) immediately\n2. **DO NOT DRIVE YOURSELF** to hospital\n3. **STAY CALM** and follow operator instructions\n4. **HAVE READY:** medical history, medications, allergies\n\n📞 **Emergency Contacts:**\n• General Emergency: 911\n• Poison Control: 1-800-222-1222\n• Mental Health Crisis: 988\n• Crisis Text Line: Text HOME to 741741\n\n🚑 **While Waiting for Help:**\n• Keep person calm and comfortable\n• Do not give food or drink\n• Have medication list ready\n• Note symptoms and when they started"
        
        # Process health-related queries
        if self.chatbot.is_health_related(message):
            return self.chatbot.process_health_query(message)
        else:
            return "🤔 I'm designed to provide health tips and information.\n\nPlease ask me about:\n• Health symptoms and treatments\n• Medical conditions\n• Prevention and wellness tips\n• Or say 'open WHO' to visit official health websites"
    
    def run(self, host='localhost', port=5000, debug=True):
        """Run the Flask app"""
        logger.info(f"🚀 Starting Flask server on {host}:{port}")
        logger.info(f"📁 Template directory: {self.app.template_folder}")
        self.app.run(host=host, port=port, debug=debug)

# Create global instance
flask_chatbot = FlaskHealthChatbot()