"""Trusted health sources configuration"""

from config.constants import HealthConstants

class TrustedSources:
    def __init__(self):
        self.sources = HealthConstants.TRUSTED_SOURCES
        self.website_commands = HealthConstants.WEBSITE_COMMANDS
    
    def is_trusted_source(self, url):
        """Check if URL is from trusted source"""
        return any(source in url for source in self.sources)
    
    def get_website_url(self, command):
        """Get website URL from voice command"""
        for site_name, url in self.website_commands.items():
            if site_name in command:
                return url
        return None