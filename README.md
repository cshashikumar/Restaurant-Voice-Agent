# 🍽️ Restaurant Voice Agent

A sophisticated voice agent system designed for restaurant operations, powered by BlandAI and Model Context Protocol (MCP). This application enables automated voice calls with restaurant-specific knowledge bases for enhanced customer service.

## 🌟 Features

- **Voice Agent Integration**: Powered by BlandAI for natural voice conversations
- **Restaurant-Specific Knowledge**: Multiple knowledge bases for different restaurant contexts
- **Dual Interface**: Both Flask API and Streamlit web interface
- **Real-time Call Tracking**: Monitor call status and progress
- **Flexible Configuration**: Support for multiple restaurants and contexts
- **Modern UI**: Clean, responsive web interface with real-time updates

## 🏪 Supported Restaurants

- **The Quartiere Restaurant**: Complete menu, desserts, happy hour, and dinner options
- **The Kaanchipa Restaurant**: Authentic cuisine and dining experience
- **Combined Mode**: Access to both restaurants' knowledge bases

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- BlandAI API key
- Restaurant knowledge base IDs

### Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd Restaurant-Voice-Agent
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**

   ```bash
   cp env_template.txt .env
   ```

   Edit the `.env` file with your configuration (see [Environment Configuration](#environment-configuration) below).

4. **Run the application**
   ```bash
   python run.py
   ```

## 🔧 Environment Configuration

Create a `.env` file in the project root with the following variables:

```env
# BlandAI Configuration
BLAND_API_KEY=your_blandai_api_key_here

# Restaurant Knowledge Base IDs
RESTAURANT_KB=KB-your_main_restaurant_kb_id
THE_QUARTIERE_DESSERTS=KB-your_desserts_kb_id
THE_QUARTIERE_HAPPY_HOUR=KB-your_happy_hour_kb_id
THE_QUARTIERE_DINNER=KB-your_dinner_kb_id
THE_KAANCHIPA_RESTAURANT=KB-your_kaanchipa_kb_id

# Optional Configuration
SECRET_KEY=your_secret_key_here
DEBUG=True
PORT=5000
LOG_LEVEL=INFO
```

### Environment Variables Explained

| Variable                   | Description                                        | Required |
| -------------------------- | -------------------------------------------------- | -------- |
| `BLAND_API_KEY`            | Your BlandAI API key for voice agent functionality | ✅ Yes   |
| `RESTAURANT_KB`            | Main restaurant knowledge base ID                  | ✅ Yes   |
| `THE_QUARTIERE_DESSERTS`   | Quartiere desserts menu knowledge base             | ✅ Yes   |
| `THE_QUARTIERE_HAPPY_HOUR` | Quartiere happy hour specials knowledge base       | ✅ Yes   |
| `THE_QUARTIERE_DINNER`     | Quartiere dinner menu knowledge base               | ✅ Yes   |
| `THE_KAANCHIPA_RESTAURANT` | Kaanchipa restaurant knowledge base                | ✅ Yes   |
| `SECRET_KEY`               | Flask secret key for session management            | ❌ No    |
| `DEBUG`                    | Enable debug mode (True/False)                     | ❌ No    |
| `PORT`                     | Port for Flask server (default: 5000)              | ❌ No    |
| `LOG_LEVEL`                | Logging level (DEBUG, INFO, WARNING, ERROR)        | ❌ No    |

## 🎮 Usage

### Running the Application

The application offers multiple run modes:

```bash
# Run both Flask API and Streamlit UI (default)
python run.py

# Run only Flask API
python run.py --mode flask

# Run only Streamlit UI
python run.py --mode streamlit
```

### Accessing the Interfaces

- **Flask API**: `http://localhost:5000`
- **Streamlit UI**: `http://localhost:8501`
- **Simple Dashboard**: `http://localhost:8501` (alternative UI)

### Making Voice Calls

#### Via Streamlit Interface

1. Open `http://localhost:8501` in your browser
2. Select restaurant context (Quartiere, Kaanchipa, or Both)
3. Enter phone number with country code (e.g., `+1234567890`)
4. Enter your message/script
5. Click "Make Call"

#### Via API

```bash
curl -X POST http://localhost:5000/api/voice/call \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+1234567890",
    "message": "Hello! This is your restaurant voice agent.",
    "restaurant_context": "both"
  }'
```

### Checking Call Status

```bash
curl http://localhost:5000/api/voice/status/{call_id}
```

## 📁 Project Structure

```
Restaurant-Voice-Agent/
├── app.py                 # Flask API application
├── blandai_client.py     # BlandAI API client
├── config.py             # Configuration management
├── run.py                # Main entry point
├── streamlit_app.py      # Full-featured Streamlit UI
├── simple_dashboard.py   # Simplified Streamlit UI
├── requirements.txt      # Python dependencies
├── env_template.txt      # Environment template
├── .env                  # Environment variables (create this)
└── menu/                 # Restaurant menu files
    ├── Q+Dessert+Menu+NEW+6.9.pdf
    ├── Q+NEW+HAPPY+HOUR+6.9.pdf
    ├── QRT_Menu_Dinner_06.23.25.pdf
    ├── QRT_Menu_Dinner_06.23.25.png
    └── QRT_Menu_Drinks_06.23.25.png
```

## 🔌 API Endpoints

### Health Check

- `GET /` - Basic health check
- `GET /api/health` - Detailed health status

### Voice Calls

- `POST /api/voice/call` - Initiate a voice call
- `GET /api/voice/status/{call_id}` - Get call status

### Example API Usage

```python
import requests

# Make a voice call
response = requests.post('http://localhost:5000/api/voice/call', json={
    'phone_number': '+1234567890',
    'message': 'Hello! This is your restaurant voice agent.',
    'restaurant_context': 'quartiere'
})

# Check call status
call_id = response.json()['call_id']
status = requests.get(f'http://localhost:5000/api/voice/status/{call_id}')
```

## 🎯 Restaurant Contexts

### Quartiere Restaurant

- **Main Menu**: Complete restaurant information
- **Desserts**: Special dessert menu and offerings
- **Happy Hour**: Time-specific promotions and deals
- **Dinner**: Evening dining options and specialties

### Kaanchipa Restaurant

- **Authentic Cuisine**: Traditional dishes and cultural information
- **Dining Experience**: Service details and atmosphere

### Combined Mode

- Access to all knowledge bases from both restaurants
- Intelligent context switching based on customer queries

## 🛠️ Development

### Adding New Restaurants

1. Add new knowledge base IDs to your `.env` file
2. Update `blandai_client.py` to include new restaurant contexts
3. Modify the UI to include new restaurant options

### Customizing Voice Agent

The voice agent can be customized through the BlandAI API parameters:

- **Voice Style**: Professional, Friendly, Casual
- **Language**: English, Spanish, French, German
- **Voice Speed**: Adjustable speech rate
- **Recording**: Enable/disable call recording
- **Interruption Handling**: Configure interruption thresholds

## 🐛 Troubleshooting

### Common Issues

1. **API Connection Failed**

   - Ensure Flask server is running on port 5000
   - Check that BlandAI API key is correctly configured
   - Verify internet connectivity

2. **Call Not Initiating**

   - Verify phone number format includes country code
   - Check BlandAI account credits and limits
   - Ensure knowledge base IDs are valid

3. **Streamlit UI Not Loading**
   - Make sure Flask API is running first
   - Check that port 8501 is available
   - Verify Streamlit installation

### Debug Mode

Enable debug mode for detailed logging:

```bash
# Set in .env file
DEBUG=True
LOG_LEVEL=DEBUG
```

## 📋 Dependencies

- **Flask**: Web framework for API
- **Streamlit**: Web UI framework
- **BlandAI**: Voice agent service
- **Requests**: HTTP client library
- **Python-dotenv**: Environment variable management

## 🔒 Security Notes

- Never commit your `.env` file to version control
- Keep your BlandAI API key secure
- Use strong secret keys in production
- Consider rate limiting for production deployments

## 📞 Support

For issues and questions:

1. Check the troubleshooting section above
2. Review the API documentation
3. Verify your environment configuration
4. Check BlandAI service status

## 🚀 Future Enhancements

- Database integration for call history
- Advanced analytics and reporting
- Multi-language support expansion
- Integration with restaurant POS systems
- Automated scheduling and reminders

---

**Built with ❤️ using Flask, Streamlit, and BlandAI**
