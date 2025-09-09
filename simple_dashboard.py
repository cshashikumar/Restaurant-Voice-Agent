import streamlit as st
import requests
import json
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Restaurant Voice Agent",
    page_icon="🍽️",
    layout="centered"
)

# Custom CSS for a clean, simple design
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    .call-form {
        background-color: #f8f9fa;
        padding: 2rem;
        border-radius: 15px;
        border: 2px solid #e9ecef;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #c3e6cb;
        margin: 1rem 0;
    }
    .error-box {
        background-color: #f8d7da;
        color: #721c24;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #f5c6cb;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        color: #0c5460;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #bee5eb;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def make_api_call(phone_number, message, restaurant_context="both"):
    """Make API call to Flask backend"""
    try:
        url = "http://localhost:5000/api/voice/call"
        data = {
            "phone_number": phone_number,
            "message": message,
            "restaurant_context": restaurant_context
        }

        response = requests.post(url, json=data, timeout=10)
        return response.json(), response.status_code

    except requests.exceptions.ConnectionError:
        return {"error": "Cannot connect to Flask API. Make sure the Flask server is running on port 5000."}, 500
    except requests.exceptions.Timeout:
        return {"error": "Request timed out. Please try again."}, 500
    except Exception as e:
        return {"error": f"Request failed: {str(e)}"}, 500

def check_api_status():
    """Check if Flask API is running"""
    try:
        response = requests.get("http://localhost:5000/", timeout=5)
        return response.status_code == 200
    except:
        return False

def main():
    # Header
    st.markdown('<h1 class="main-header">🍽️ Restaurant Voice Agent</h1>', unsafe_allow_html=True)

    # API Status Check
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔍 Check API Status", use_container_width=True):
            if check_api_status():
                st.markdown('<div class="success-box">✅ Flask API is running and ready!</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="error-box">❌ Flask API is not running. Please start it first with: python run.py --mode flask</div>', unsafe_allow_html=True)

    st.divider()

    # Test Call Section
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.subheader("🧪 Test Call")
    st.write("Select which restaurant to represent and make a test call:")

    # Restaurant selection
    restaurant_choice = st.selectbox(
        "🏪 Select Restaurant Context:",
        ["both", "quartiere", "kaanchipa"],
        format_func=lambda x: {
            "both": "🍽️ Both Restaurants (Quartiere & Kaanchipa)",
            "quartiere": "🏛️ The Quartiere Restaurant Only",
            "kaanchipa": "🌶️ The Kaanchipa Restaurant Only"
        }[x],
        help="Choose which restaurant(s) the voice agent should represent"
    )

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("📞 Make Test Call to +15623846542", use_container_width=True, type="primary"):
            with st.spinner("🔄 Making test call..."):
                test_message = "Hello! This is a test call from the Restaurant Voice Agent. "
                if restaurant_choice == "quartiere":
                    test_message += "I represent The Quartiere Restaurant and can help you with our menu, desserts, happy hour specials, and dinner options. "
                elif restaurant_choice == "kaanchipa":
                    test_message += "I represent The Kaanchipa Restaurant and can help you with our authentic cuisine and dining experience. "
                else:
                    test_message += "I can help you with information about both The Quartiere Restaurant and The Kaanchipa Restaurant. "
                test_message += "This is an automated test to verify the system is working correctly. Thank you for your time!"

                response, status_code = make_api_call(
                    "+15623846542",
                    test_message,
                    restaurant_choice
                )

            if status_code == 200:
                st.markdown('<div class="success-box">✅ Test call initiated successfully!</div>', unsafe_allow_html=True)
                with st.expander("📋 Test Call Details", expanded=True):
                    st.json(response)
                if 'call_id' in response:
                    st.session_state['last_call_id'] = response['call_id']
                    st.info(f"📞 Test Call ID: {response['call_id']}")
            else:
                error_msg = response.get('error', 'Unknown error occurred')
                st.markdown(f'<div class="error-box">❌ Test call failed: {error_msg}</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Main Call Form
    st.markdown('<div class="call-form">', unsafe_allow_html=True)
    st.subheader("📞 Make a Custom Voice Call")

    with st.form("voice_call_form", clear_on_submit=True):
        # Restaurant Context Selection
        restaurant_context = st.selectbox(
            "🏪 Restaurant Context:",
            ["both", "quartiere", "kaanchipa"],
            format_func=lambda x: {
                "both": "🍽️ Both Restaurants (Quartiere & Kaanchipa)",
                "quartiere": "🏛️ The Quartiere Restaurant Only",
                "kaanchipa": "🌶️ The Kaanchipa Restaurant Only"
            }[x],
            help="Choose which restaurant(s) the voice agent should represent"
        )

        # Phone Number Input
        phone_number = st.text_input(
            "📱 Phone Number",
            placeholder="+1234567890",
            help="Enter the phone number to call (include country code like +1 for US)"
        )

        # Message Input
        message = st.text_area(
            "💬 Message",
            placeholder="Hello! This is your restaurant voice agent calling. How can I help you today?",
            height=100,
            help="Enter the message that will be spoken by the voice agent"
        )

        # Submit Button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            submitted = st.form_submit_button("🚀 Make Call", use_container_width=True, type="primary")

        if submitted:
            if not phone_number or not message:
                st.error("❌ Please fill in both phone number and message fields.")
            else:
                # Show loading spinner
                with st.spinner("🔄 Initiating voice call..."):
                    response, status_code = make_api_call(phone_number, message, restaurant_context)

                if status_code == 200:
                    st.markdown('<div class="success-box">✅ Voice call initiated successfully!</div>', unsafe_allow_html=True)

                    # Show response details
                    with st.expander("📋 Call Details", expanded=True):
                        st.json(response)

                    # Store call ID for tracking
                    if 'call_id' in response:
                        st.session_state['last_call_id'] = response['call_id']
                        st.info(f"📞 Call ID: {response['call_id']}")

                else:
                    error_msg = response.get('error', 'Unknown error occurred')
                    st.markdown(f'<div class="error-box">❌ Failed to initiate call: {error_msg}</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Call Status Section
    if 'last_call_id' in st.session_state:
        st.divider()
        st.subheader("📊 Call Status")

        call_id = st.session_state['last_call_id']
        st.info(f"🔍 Tracking Call ID: `{call_id}`")

        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🔄 Check Status", use_container_width=True):
                try:
                    response = requests.get(f"http://localhost:5000/api/voice/status/{call_id}", timeout=5)
                    if response.status_code == 200:
                        st.success("✅ Status retrieved successfully!")
                        st.json(response.json())
                    else:
                        st.error("❌ Failed to get call status")
                except:
                    st.error("❌ Cannot connect to API to check status")

    # Instructions
    st.divider()
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.markdown("""
    ### 📋 How to Use:
    1. **Start the Flask API**: Run `python run.py --mode flask` in your terminal
    2. **Check API Status**: Click the "Check API Status" button above
    3. **Make a Call**: Fill in the phone number and message, then click "Make Call"
    4. **Track Status**: Use the call ID to check the status of your call

    ### 🔧 Troubleshooting:
    - Make sure Flask API is running on port 5000
    - Check that your phone number includes country code (e.g., +1 for US)
    - Ensure you have a valid BlandAI API key configured
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    # Footer
    st.markdown("""
    ---
    <div style='text-align: center; color: #666; padding: 1rem;'>
        <p><strong>Restaurant Voice Agent</strong> - Powered by BlandAI & Model Context Protocol</p>
        <p>Built with Flask & Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
