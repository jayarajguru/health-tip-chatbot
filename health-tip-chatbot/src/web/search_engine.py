"""Enhanced search functionality for health information"""

from googlesearch import search
import requests
from src.web.trusted_sources import TrustedSources
from src.utils.logger import get_logger
import time

logger = get_logger(__name__)

class HealthSearchEngine:
    def __init__(self):
        self.trusted_sources = TrustedSources()
    
    def search_health_info(self, query):
        """Search for health information from trusted sources"""
        try:
            # First try to get quick tips for common issues
            quick_tips = self._get_quick_health_tips(query)
            if quick_tips:
                return [f"QUICK_TIPS:{quick_tips}"]
            
            search_query = self._build_search_query(query)
            logger.info(f"Searching for: {search_query}")
            
            urls = []
            try:
                for url in search(search_query, num_results=8, lang="en", advanced=False):
                    if self.trusted_sources.is_trusted_source(url):
                        urls.append(url)
                    if len(urls) >= 4:  # Limit to 4 URLs
                        break
                
                # If no trusted URLs found, try a broader search
                if not urls:
                    logger.info("No trusted URLs found, trying broader search")
                    broader_query = f"{query} health information medical advice"
                    for url in search(broader_query, num_results=5, lang="en", advanced=False):
                        urls.append(url)
                        if len(urls) >= 3:
                            break
                
            except Exception as search_error:
                logger.warning(f"Google search failed: {search_error}")
                # Fallback to direct URL generation
                urls = self._generate_fallback_urls(query)
            
            logger.info(f"Found {len(urls)} URLs")
            return urls
            
        except Exception as e:
            logger.error(f"Search error: {e}")
            return self._generate_fallback_urls(query)
    
    def _get_quick_health_tips(self, query):
        """Provide quick tips for common health issues"""
        quick_responses = {
            'headache': """
🤕 **Headache Relief Tips:**
• Rest in a quiet, dark room
• Apply cool compress to forehead
• Stay hydrated - drink plenty of water
• Massage temples and neck
• Avoid screen time and bright lights
• Consider over-the-counter pain relief
• Practice deep breathing exercises

💡 If headaches persist or are severe, consult a healthcare provider.
            """,
            'cold': 
            """
😷 **Cold Symptom Relief:**
• Get plenty of rest
• Drink warm fluids (tea, broth)
• Use a humidifier for congestion
• Gargle salt water for sore throat
• Use saline nasal spray
• Take vitamin C and zinc
• Wash hands frequently to prevent spread

💡 Most colds resolve in 7-10 days. See a doctor if symptoms worsen.
            """,
            'fever': 
            """
🌡️ **Fever Management:**
• Rest and drink plenty of fluids
• Use fever-reducing medication as directed
• Apply cool compresses
• Wear lightweight clothing
• Take lukewarm baths
• Monitor temperature regularly
• Eat light, easy-to-digest foods

💡 Seek medical attention if fever is high (over 103°F/39.4°C) or lasts more than 3 days.
            """,
            'cough': 
            """
🤧 **Cough Relief Methods:**
• Drink warm liquids (tea with honey)
• Use cough drops or lozenges
• Try steam inhalation
• Use a humidifier at night
• Avoid irritants (smoke, dust)
• Elevate head while sleeping
• Consider over-the-counter cough syrup

💡 See a doctor if cough persists beyond 3 weeks or is accompanied by breathing difficulties.
            """,
            'sore throat': 
            """
🦠 **Sore Throat Relief:**
• Gargle with warm salt water
• Drink warm tea with honey
• Use throat lozenges
• Stay hydrated
• Use a humidifier
• Avoid acidic or spicy foods
• Get plenty of rest

💡 If sore throat is severe or lasts more than a week, consult a doctor.
            """
        }
        
        query_lower = query.lower()
        for key, response in quick_responses.items():
            if key in query_lower:
                return response.strip()
        
        return None
    
    def _build_search_query(self, query):
        """Build search query with trusted sources"""
        # Simple query for better results
        return f"{query} health tips site:who.int OR site:cdc.gov OR site:mayoclinic.org OR site:webmd.com OR site:healthline.com"
    
    def _generate_fallback_urls(self, query):
        """Generate fallback URLs when search fails"""
        fallback_urls = [
            "https://www.who.int/health-topics",
            "https://www.cdc.gov/health-topics.html",
            "https://www.mayoclinic.org/diseases-conditions",
            "https://www.webmd.com/default.htm"
        ]
        return fallback_urls
    
    def quick_health_search(self, symptom):
        """Quick search for common symptoms"""
        return self.search_health_info(symptom)