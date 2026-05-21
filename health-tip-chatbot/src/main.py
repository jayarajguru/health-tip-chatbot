"""Main entry point for the Health Tip Chatbot"""

from src.chatbot.enhanced_chatbot import EnhancedHealthChatbot
from src.web.flask_app import flask_chatbot
from src.utils.logger import setup_logging
import logging
import argparse

def main():
    """Main function to run the health tip chatbot"""
    setup_logging()
    logger = logging.getLogger('health_chatbot')
    
    parser = argparse.ArgumentParser(description='Health Tip Chatbot')
    parser.add_argument('--mode', choices=['cli', 'web'], default='cli', 
                       help='Run in CLI mode or Web mode')
    parser.add_argument('--host', default='localhost', help='Host for web server')
    parser.add_argument('--port', type=int, default=5000, help='Port for web server')
    
    args = parser.parse_args()
    
    try:
        if args.mode == 'web':
            print("=== Health Tip Chatbot (Web Mode) ===")
            print(f"Starting web server on http://{args.host}:{args.port}")
            flask_chatbot.run(host=args.host, port=args.port)
        else:
            print("=== Health Tip Chatbot (CLI Mode) ===")
            print("Initializing...")
            chatbot = EnhancedHealthChatbot()
            chatbot.start()
        
    except KeyboardInterrupt:
        print("\nChatbot stopped by user.")
    except Exception as e:
        logger.error(f"Failed to start chatbot: {e}")
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()