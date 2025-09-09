import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Base configuration class"""
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    PORT = int(os.getenv('PORT', 5000))

    # BlandAI Configuration
    BLANDAI_API_KEY = os.getenv('BLAND_API_KEY') or os.getenv('BLANDAI_API_KEY')
    BLANDAI_API_URL = os.getenv('BLANDAI_API_URL', 'https://api.bland.ai')

    # Restaurant Knowledge Base
    RESTAURANT_KB = os.getenv('RESTAURANT_KB')

    # Model Context Protocol Configuration
    MCP_SERVER_URL = os.getenv('MCP_SERVER_URL')
    MCP_API_KEY = os.getenv('MCP_API_KEY')

    # Database Configuration
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///restaurant_voice_agent.db')

    # Logging Configuration
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    LOG_LEVEL = 'DEBUG'

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    LOG_LEVEL = 'WARNING'

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DATABASE_URL = 'sqlite:///:memory:'

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
