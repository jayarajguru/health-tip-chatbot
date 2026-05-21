"""Logging configuration"""

import logging
import logging.config
from config.settings import LOGGING_CONFIG

def setup_logging():
    """Setup logging configuration"""
    logging.config.dictConfig(LOGGING_CONFIG)

def get_logger(name):
    """Get logger instance"""
    return logging.getLogger(name)