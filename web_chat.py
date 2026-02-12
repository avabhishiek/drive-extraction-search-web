from flask import Flask, render_template, request, jsonify, session
from flask_socketio import SocketIO, emit
import os
import json
from datetime import datetime
from agentic_framework import AgenticFramework
import uuid

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this'
socketio = SocketIO(app, cors_allowed_origins="*")

# Global framework instance
framework = None

def init_framework():
    """Initialize the agentic framework"""
    global framework
    try:
        framework = AgenticFramework()
        return True
    except ValueError as e:
        print(f"Error initializing framework: {e}")
        return False

@app.route('/')
def index():
    """Main chat interface"""
    return render_template('chat.html')

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'framework_ready': framework is not None
    })

@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    session['user_id'] = str(uuid.uuid4())
    emit('connected', {'message': 'Connected to Agentic Framework Chat!'})
    
    # Send welcome message
    welcome_msg = {
        'type': 'assistant',
        'content': """🔍 Welcome to your Agentic Research Assistant!

I can help you:
• 📂 Search your Google Drive for relevant PDFs
• 📄 Extract and analyze document content  
• 🏥 Find medical information from RadiologyAssistant.nl
• 🧠 Provide comprehensive answers combining both sources

Try asking: "Find MRI safety protocols for cardiac patients" """,
        'timestamp': datetime.now().isoformat(),
        'sources': []
    }
    emit('message', welcome_msg)

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    print(f"Client {session.get('user_id', 'unknown')} disconnected")

@socketio.on('send_message')
def handle_message(data):
    """Handle incoming messages from client"""
    global framework
    
    if not framework:
        emit('error', {'message': 'Framework not initialized. Please check your API keys.'})
        return
    
    user_message = data.get('message', '').strip()
    if not user_message:
        return
    
    # Echo user message back
    user_msg = {
        'type': 'user',
        'content': user_message,
        'timestamp': datetime.now().isoformat()
    }
    emit('message', user_msg)
    
    # Send typing indicator
    emit('typing', {'typing': True})
    
    try:
        # Process with framework
        response = framework.process_query(user_message)
        
        # Send response
        assistant_msg = {
            'type': 'assistant',
            'content': response,
            'timestamp': datetime.now().isoformat(),
            'sources': ['Google Drive PDFs', 'RadiologyAssistant.nl']
        }
        emit('message', assistant_msg)
        
    except Exception as e:
        error_msg = {
            'type': 'error',
            'content': f"Sorry, I encountered an error: {str(e)}",
            'timestamp': datetime.now().isoformat()
        }
        emit('message', error_msg)
    
    finally:
        # Remove typing indicator
        emit('typing', {'typing': False})

if __name__ == '__main__':
    # Initialize framework
    if not init_framework():
        print("Failed to initialize framework. Please check your OPENAI_API_KEY.")
        exit(1)
    
    print("🚀 Starting Web Chat Interface...")
    print("📱 Open your browser to: http://localhost:5000")
    
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)