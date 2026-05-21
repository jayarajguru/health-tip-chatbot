"""Application settings and configuration"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Path configurations
LOG_DIR = BASE_DIR / "logs"
DATA_DIR = BASE_DIR / "src" / "data"

# Ensure directories exist
LOG_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)

# Flask configuration
FLASK_CONFIG = {
    'DEBUG': True,
    'SECRET_KEY': 'health-chatbot-secret-key',
    'HOST': 'localhost',
    'PORT': 5000
}

# Logging configuration
LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        },
    },
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': LOG_DIR / 'health_chatbot.log',
            'formatter': 'standard'
        },
        'error_file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': LOG_DIR / 'error.log',
            'formatter': 'standard'
        },
    },
    'loggers': {
        'health_chatbot': {
            'handlers': ['file', 'error_file'],
            'level': 'INFO',
            'propagate': True
        }
    }
}