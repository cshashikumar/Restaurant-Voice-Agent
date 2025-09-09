from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
import logging
from datetime import datetime
from blandai_client import BlandAIClient

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here')

# Initialize BlandAI client
try:
    blandai_client = BlandAIClient()
    logger.info("BlandAI client initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize BlandAI client: {str(e)}")
    blandai_client = None

@app.route('/')
def home():
    """Health check endpoint"""
    return jsonify({
        'status': 'success',
        'message': 'Restaurant Voice Agent API is running',
        'version': '1.0.0'
    })

@app.route('/api/health')
def health_check():
    """Detailed health check"""
    return jsonify({
        'status': 'healthy',
        'service': 'restaurant-voice-agent',
        'timestamp': str(datetime.now())
    })

@app.route('/api/voice/call', methods=['POST'])
def make_voice_call():
    """Endpoint to initiate voice calls using BlandAI"""
    try:
        data = request.get_json()

        # Validate required fields
        required_fields = ['phone_number', 'message']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'error': f'Missing required field: {field}'
                }), 400

        # Check if BlandAI client is available
        if not blandai_client:
            return jsonify({
                'error': 'BlandAI client not initialized. Please check your API key configuration.'
            }), 500

        # Extract call parameters
        phone_number = data['phone_number']
        message = data['message']
        restaurant_context = data.get('restaurant_context', 'both')

        # Optional parameters - start with minimal set
        call_params = {
            'wait_for_greeting': False,  # Agent will speak first
            'record': True,
            'restaurant_context': restaurant_context
        }

        # Add optional parameters only if provided
        if 'voice_style' in data:
            call_params['voice'] = data['voice_style']
        if 'language' in data:
            call_params['language'] = data['language']
        if 'voice_speed' in data:
            call_params['temperature'] = data['voice_speed']

        logger.info(f"Making voice call to {phone_number}")

        # Make the call using BlandAI
        result = blandai_client.make_call(phone_number, message, **call_params)

        if result['success']:
            return jsonify({
                'status': 'success',
                'message': 'Voice call initiated successfully',
                'call_id': result['call_id'],
                'blandai_response': result['data']
            })
        else:
            return jsonify({
                'error': 'Failed to initiate voice call',
                'details': result['error']
            }), 500

    except Exception as e:
        logger.error(f"Error in make_voice_call: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500

@app.route('/api/voice/status/<call_id>', methods=['GET'])
def get_call_status(call_id):
    """Get status of a voice call using BlandAI"""
    try:
        # Check if BlandAI client is available
        if not blandai_client:
            return jsonify({
                'error': 'BlandAI client not initialized. Please check your API key configuration.'
            }), 500

        logger.info(f"Getting call status for {call_id}")

        # Get call status from BlandAI
        result = blandai_client.get_call_status(call_id)

        if result['success']:
            return jsonify({
                'call_id': call_id,
                'status': 'success',
                'data': result['data'],
                'timestamp': str(datetime.now())
            })
        else:
            return jsonify({
                'call_id': call_id,
                'error': 'Failed to get call status',
                'details': result['error']
            }), 500

    except Exception as e:
        logger.error(f"Error in get_call_status: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'

    logger.info(f"Starting Flask app on port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)
