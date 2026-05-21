"""Helper functions"""

import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from config.constants import HealthConstants

# Download NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

def is_health_related(query):
    """Check if query is health-related using NLP"""
    query = query.lower()
    
    # Simple keyword matching
    if any(keyword in query for keyword in HealthConstants.HEALTH_KEYWORDS):
        return True
    
    # Advanced NLP processing
    tokens = word_tokenize(query)
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [word for word in tokens if word not in stop_words]
    
    # Check if any health-related words are in the filtered tokens
    health_tokens = [word for word in filtered_tokens if word in HealthConstants.HEALTH_KEYWORDS]
    
    return len(health_tokens) > 0

def clean_user_input(text):
    """Clean and normalize user input"""
    if not text:
        return ""
    text = re.sub(r'[^\w\s]', '', text.lower())
    return text.strip()

def extract_keywords(text):
    """Extract keywords from text using NLP"""
    tokens = word_tokenize(text.lower())
    stop_words = set(stopwords.words('english'))
    keywords = [word for word in tokens if word not in stop_words and len(word) > 2]
    return keywords