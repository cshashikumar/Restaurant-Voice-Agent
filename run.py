#!/usr/bin/env python3
"""
Main entry point for the Restaurant Voice Agent application.
This script can be used to run both Flask and Streamlit applications.
"""

import os
import sys
import subprocess
import argparse
from config import config

def run_flask(standalone=True):
    """Run the Flask application"""
    print("🚀 Starting Flask application...")
    os.environ['FLASK_APP'] = 'app.py'
    os.environ['FLASK_ENV'] = 'development'

    # Import here to avoid circular imports
    from app import app

    port = config['default'].PORT
    debug = config['default'].DEBUG

    print(f"📡 Flask server starting on http://localhost:{port}")
    print(f"🔧 Debug mode: {'ON' if debug and standalone else 'OFF'}")

    # Enable debug mode only when running standalone (not in thread)
    if standalone:
        app.run(host='0.0.0.0', port=port, debug=debug, use_reloader=debug)
    else:
        # Disable debug mode when running in thread to avoid signal issues
        app.run(host='0.0.0.0', port=port, debug=False, use_reloader=False)

def run_streamlit():
    """Run the Streamlit application"""
    print("🎨 Starting Streamlit UI...")

    # Check if streamlit is installed
    try:
        import streamlit
    except ImportError:
        print("❌ Streamlit not found. Please install it with: pip install streamlit")
        sys.exit(1)

    # Run streamlit with localhost address
    subprocess.run([
        sys.executable, '-m', 'streamlit', 'run', 'simple_dashboard.py',
        '--server.port', '8501',
        '--server.address', 'localhost'
    ])

def run_both():
    """Run both Flask and Streamlit applications"""
    import threading
    import time

    print("🚀 Starting both Flask and Streamlit applications...")

    # Start Flask in a separate thread (standalone=False to disable debug mode)
    flask_thread = threading.Thread(target=lambda: run_flask(standalone=False), daemon=True)
    flask_thread.start()

    # Wait a moment for Flask to start
    time.sleep(2)

    # Start Streamlit in the main thread
    run_streamlit()

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='Restaurant Voice Agent Application')
    parser.add_argument(
        '--mode',
        choices=['flask', 'streamlit', 'both'],
        default='both',
        help='Choose which application to run (default: both)'
    )

    args = parser.parse_args()

    print("🍽️ Restaurant Voice Agent")
    print("=" * 50)

    if args.mode == 'flask':
        run_flask()
    elif args.mode == 'streamlit':
        run_streamlit()
    elif args.mode == 'both':
        run_both()

if __name__ == '__main__':
    main()
