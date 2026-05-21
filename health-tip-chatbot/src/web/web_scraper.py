"""Enhanced web scraping functionality for health information"""

import requests
from bs4 import BeautifulSoup
from src.utils.logger import get_logger
import re
import time

logger = get_logger(__name__)

class HealthWebScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
    
    def extract_health_content(self, url):
        """Extract health content from web page"""
        try:
            logger.info(f"Scraping content from: {url}")
            
            # Add delay to be respectful to servers
            time.sleep(1)
            
            response = requests.get(url, headers=self.headers, timeout=15)
            response.raise_for_status()
            
            # Check if content is HTML
            if 'text/html' not in response.headers.get('content-type', ''):
                logger.warning(f"Non-HTML content from {url}")
                return None
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove unwanted elements
            for element in soup(["script", "style", "nav", "header", "footer", "aside", "form", "button"]):
                element.decompose()
            
            # Try different content extraction strategies
            content = self._extract_with_selectors(soup)
            if not content:
                content = self._extract_main_content(soup)
            
            cleaned_content = self._clean_content(content)
            
            if cleaned_content and len(cleaned_content) > 50:
                meaningful_content = self._extract_meaningful_content(cleaned_content)
                logger.info(f"Successfully extracted {len(meaningful_content)} characters from {url}")
                return meaningful_content
            
            logger.warning(f"Insufficient content extracted from {url}")
            return None
            
        except Exception as e:
            logger.error(f"Scraping error for {url}: {e}")
            return None
    
    def _extract_with_selectors(self, soup):
        """Extract content using common content selectors"""
        content_selectors = [
            "article", 
            ".content", ".main-content", ".article-content",
            ".post-content", ".entry-content", ".story-content",
            "[role='main']", "main",
            ".health-content", ".medical-content",
            "#content", "#main", "#article"
        ]
        
        for selector in content_selectors:
            try:
                elements = soup.select(selector)
                if elements:
                    content = " ".join([elem.get_text(separator=" ", strip=True) for elem in elements])
                    if len(content) > 200:
                        return content
            except Exception as e:
                logger.debug(f"Selector {selector} failed: {e}")
                continue
        
        return None
    
    def _extract_main_content(self, soup):
        """Extract main content using heuristic approach"""
        # Try to find the main content area
        main_content = soup.find('main') or soup.find('article')
        if main_content:
            return main_content.get_text(separator=" ", strip=True)
        
        # Fallback to body text with some filtering
        body = soup.find('body')
        if body:
            # Get all text and filter out short paragraphs
            all_text = body.get_text(separator=" ", strip=True)
            paragraphs = [p.strip() for p in all_text.split('\n') if len(p.strip()) > 50]
            return " ".join(paragraphs)
        
        return soup.get_text(separator=" ", strip=True)
    
    def _clean_content(self, text):
        """Clean and format extracted text"""
        if not text:
            return ""
        
        # Remove extra whitespace and newlines
        text = re.sub(r'\s+', ' ', text)
        text = text.strip()
        
        # Remove references like [1], [2], etc.
        text = re.sub(r'\[\d+\]', '', text)
        
        # Remove excessive punctuation
        text = re.sub(r'[\.!?]{2,}', '.', text)
        
        # Remove common unwanted patterns
        unwanted_patterns = [
            r'share this article',
            r'related articles',
            r'read more',
            r'click here',
            r'subscribe',
            r'sign up',
            r'follow us',
            r'copyright',
            r'all rights reserved'
        ]
        
        for pattern in unwanted_patterns:
            text = re.sub(pattern, '', text, flags=re.IGNORECASE)
        
        return text
    
    def _extract_meaningful_content(self, text):
        """Extract the most meaningful part of the content"""
        # Split into sentences
        sentences = re.split(r'[.!?]+', text)
        meaningful_sentences = []
        total_length = 0
        
        for sentence in sentences:
            sentence = sentence.strip()
            # Filter out very short sentences and sentences that are likely navigation/menu items
            if (len(sentence) > 20 and 
                not sentence.isupper() and 
                not sentence.startswith(('http', 'www')) and
                len(sentence.split()) > 3):
                
                meaningful_sentences.append(sentence)
                total_length += len(sentence)
                
                # Stop when we have enough content
                if total_length > 600:
                    break
        
        result = '. '.join(meaningful_sentences)
        if result and not result.endswith('.'):
            result += '.'
        
        return result if result and len(result) > 50 else None
    
    def scrape_health_tips(self, query):
        """Specialized method for scraping health tips"""
        try:
            # For common health issues, provide predefined tips
            common_tips = {
                'headache': """
                For headache relief:
                • Rest in a quiet, dark room
                • Apply a cool compress to your forehead
                • Stay hydrated by drinking water
                • Consider over-the-counter pain relievers
                • Avoid screen time and bright lights
                • Practice relaxation techniques
                """,
                'cold': """
                For cold symptoms:
                • Get plenty of rest
                • Drink warm fluids like tea or broth
                • Use a humidifier to ease congestion
                • Gargle with salt water for sore throat
                • Use over-the-counter cold medications
                • Wash hands frequently to prevent spread
                """,
                'fever': """
                For fever management:
                • Rest and drink plenty of fluids
                • Use fever-reducing medication as directed
                • Apply cool compresses to forehead
                • Take a lukewarm bath
                • Wear lightweight clothing
                • Monitor temperature regularly
                """,
                'cough': """
                For cough relief:
                • Stay hydrated with warm liquids
                • Use cough drops or lozenges
                • Try honey in warm tea
                • Use a humidifier in your room
                • Avoid irritants like smoke
                • Consider over-the-counter cough syrup
                """
            }
            
            query_lower = query.lower()
            for key, tips in common_tips.items():
                if key in query_lower:
                    return tips.strip()
            
            return None
            
        except Exception as e:
            logger.error(f"Error in scrape_health_tips: {e}")
            return None