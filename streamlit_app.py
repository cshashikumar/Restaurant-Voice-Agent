import streamlit as st
import requests
import json
from datetime import datetime
import time

# Page configuration
st.set_page_config(
    page_title="Restaurant Voice Agent",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 2rem;
    }
    .call-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 4px solid #FF6B6B;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #c3e6cb;
    }
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #f5c6cb;
    }
</style>
""", unsafe_allow_html=True)

# API Configuration
API_BASE_URL = "http://localhost:5000"

def make_api_request(endpoint, method="GET", data=None):
    """Make API request to Flask backend"""
    try:
        url = f"{API_BASE_URL}{endpoint}"

        if method == "GET":
            response = requests.get(url)
        elif method == "POST":
            response = requests.post(url, json=data)

        return response.json(), response.status_code
    except requests.exceptions.ConnectionError:
        return {"error": "Cannot connect to Flask API. Make sure the Flask server is running."}, 500
    except Exception as e:
        return {"error": f"Request failed: {str(e)}"}, 500

def main():
    # Header
    st.markdown('<h1 class="main-header">🍽️ Restaurant Voice Agent</h1>', unsafe_allow_html=True)

    # Sidebar
    with st.sidebar:
        st.header("📞 Voice Agent Controls")

        # API Status Check
        st.subheader("API Status")
        if st.button("Check API Status"):
            with st.spinner("Checking API..."):
                response, status_code = make_api_request("/api/health")
                if status_code == 200:
                    st.success("✅ API is running")
                else:
                    st.error("❌ API is not responding")

        st.divider()

        # Configuration
        st.subheader("Configuration")
        api_url = st.text_input("API URL", value=API_BASE_URL, help="Base URL for the Flask API")

        # Update global API_BASE_URL if changed
        if api_url != API_BASE_URL:
            globals()['API_BASE_URL'] = api_url

    # Main content area
    col1, col2 = st.columns([2, 1])

    with col1:
        st.header("📞 Make Voice Call")

        # Call form
        with st.form("voice_call_form"):
            st.subheader("Call Details")

            phone_number = st.text_input(
                "Phone Number",
                placeholder="+1234567890",
                help="Enter the phone number to call (include country code)"
            )

            message = st.text_area(
                "Message/Script",
                placeholder="Enter the message or script for the voice agent...",
                height=150,
                help="The message that will be spoken by the voice agent"
            )

            # Advanced options
            with st.expander("Advanced Options"):
                voice_speed = st.slider("Voice Speed", 0.5, 2.0, 1.0, 0.1)
                voice_style = st.selectbox("Voice Style", ["Professional", "Friendly", "Casual"])
                language = st.selectbox("Language", ["English", "Spanish", "French", "German"])

            submitted = st.form_submit_button("🚀 Make Call", use_container_width=True)

            if submitted:
                if not phone_number or not message:
                    st.error("Please fill in both phone number and message fields.")
                else:
                    # Prepare call data
                    call_data = {
                        "phone_number": phone_number,
                        "message": message,
                        "voice_speed": voice_speed,
                        "voice_style": voice_style,
                        "language": language
                    }

                    # Make API call
                    with st.spinner("Initiating voice call..."):
                        response, status_code = make_api_request("/api/voice/call", "POST", call_data)

                        if status_code == 200:
                            st.success("✅ Voice call initiated successfully!")
                            st.json(response)

                            # Store call ID for tracking
                            if 'call_id' in response:
                                st.session_state['last_call_id'] = response['call_id']
                        else:
                            st.error(f"❌ Failed to initiate call: {response.get('error', 'Unknown error')}")

    with col2:
        st.header("📊 Call Status")

        # Show last call status
        if 'last_call_id' in st.session_state:
            call_id = st.session_state['last_call_id']

            st.info(f"Tracking Call ID: `{call_id}`")

            if st.button("🔄 Refresh Status"):
                with st.spinner("Checking call status..."):
                    response, status_code = make_api_request(f"/api/voice/status/{call_id}")

                    if status_code == 200:
                        st.success("✅ Call status retrieved")
                        st.json(response)
                    else:
                        st.error(f"❌ Failed to get status: {response.get('error', 'Unknown error')}")

        else:
            st.info("No active calls to track. Make a call first!")

        st.divider()

        # Call history (placeholder)
        st.subheader("📋 Recent Calls")
        st.info("Call history feature will be implemented with database integration.")

    # Footer
    st.divider()
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 1rem;'>
        <p>Restaurant Voice Agent - Powered by BlandAI & Model Context Protocol</p>
        <p>Built with Flask & Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
