"""Constants for the Health Tip Chatbot"""

class VoiceConstants:
    SPEECH_RATE = 150
    SPEECH_VOLUME = 0.8
    VOICE_RETRY_COUNT = 3
    LISTEN_TIMEOUT = 10
    PHRASE_TIME_LIMIT = 10

class WebConstants:
    REQUEST_TIMEOUT = 10
    MAX_CONTENT_LENGTH = 500
    SEARCH_RESULTS_COUNT = 5

class HealthConstants:
    TRUSTED_SOURCES = [
        "who.int",
        "cdc.gov", 
        "mayoclinic.org",
        "webmd.com",
        "healthline.com",
        "nih.gov"
    ]
    
    WEBSITE_COMMANDS = {
        "who": "https://www.who.int/",
        "cdc": "https://www.cdc.gov/",
        "mayo clinic": "https://www.mayoclinic.org/",
        "webmd": "https://www.webmd.com/",
        "healthline": "https://www.healthline.com/"
    }
    
    HEALTH_KEYWORDS = [
        'health', 'disease', 'symptom', 'treatment', 'medicine', 'doctor',
        'fever', 'headache', 'cold', 'cough', 'pain', 'exercise', 'diet',
        'nutrition', 'vitamin', 'covid', 'vaccine', 'blood pressure',
        'diabetes', 'asthma', 'allergy', 'sleep', 'mental health',
        'first aid', 'emergency', 'prevention', 'tips', 'advice'
    ]