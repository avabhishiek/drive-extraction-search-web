import os
import sys
from chat_interface import InteractiveChatInterface
from agentic_framework import AgenticFramework

def main():
    """Main entry point - choose between different interface modes"""
    
    # Check for command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] in ['--simple', '-s']:
            # Simple mode (original interface)
            run_simple_mode()
        elif sys.argv[1] in ['--chat', '-c']:
            # Terminal chat mode (new interface) 
            run_chat_mode()
        elif sys.argv[1] in ['--web', '-w']:
            # Web chat mode
            run_web_mode()
        elif sys.argv[1] in ['--help', '-h']:
            print_help()
        else:
            print(f"Unknown argument: {sys.argv[1]}")
            print_help()
    else:
        # Default to terminal chat mode
        run_chat_mode()

def run_web_mode():
    """Run the web-based chat interface"""
    try:
        from web_chat import app, socketio, init_framework
        
        # Initialize framework
        if not init_framework():
            print("❌ Failed to initialize framework. Please check your OPENAI_API_KEY.")
            return
        
        print("🚀 Starting Web Chat Interface...")
        print("📱 Open your browser to: http://localhost:5000")
        print("Press Ctrl+C to stop the server")
        
        socketio.run(app, debug=False, host='0.0.0.0', port=5000)
        
    except ImportError as e:
        print("❌ Web interface dependencies not installed.")
        print("Install with: pip install flask flask-socketio")
        print(f"Error: {e}")
    except Exception as e:
        print(f"❌ Error starting web interface: {e}")

def run_chat_mode():
    """Run the interactive chat interface"""
    chat = InteractiveChatInterface()
    chat.run()

def run_simple_mode():
    """Run the original simple interface"""
    # Set up OpenAI API key
    if not os.getenv("OPENAI_API_KEY"):
        api_key = input("Enter your OpenAI API key: ")
        os.environ["OPENAI_API_KEY"] = api_key
    
    print("Initializing Agentic Framework...")
    try:
        framework = AgenticFramework()
    except ValueError as e:
        print(f"Error: {e}")
        return
    
    print("\nAgentic Framework Ready!")
    print("This system will:")
    print("1. Search your Google Drive for relevant folders based on your prompt")
    print("2. Read PDF content from the selected folder")
    print("3. Search RadiologyAssistant.nl for related information")
    print("4. Provide a comprehensive response\n")
    
    while True:
        user_prompt = input("Enter your query (or 'quit' to exit): ")
        
        if user_prompt.lower() == 'quit':
            break
        
        if user_prompt.strip():
            print("\nProcessing your request...")
            result = framework.process_query(user_prompt)
            print(f"\nResult:\n{result}\n")
            print("-" * 50)

def print_help():
    """Print help information"""
    print("Agentic Framework - Google Drive PDF Search & Medical Research Assistant")
    print()
    print("Usage:")
    print("  python main.py              # Start terminal chat mode (default)")
    print("  python main.py --chat       # Start terminal chat mode")
    print("  python main.py --web        # Start web-based chat interface")
    print("  python main.py --simple     # Start simple Q&A mode")
    print("  python main.py --help       # Show this help message")
    print()
    print("Interface Options:")
    print()
    print("🖥️  Terminal Chat Mode (--chat):")
    print("  • Interactive conversation in terminal")
    print("  • Conversation history and persistence")
    print("  • Commands: quit, clear, history, help")
    print("  • Streaming responses with visual formatting")
    print()
    print("🌐 Web Chat Mode (--web):")
    print("  • Modern web-based chat interface")
    print("  • Real-time messaging with Socket.IO")
    print("  • Beautiful UI with typing indicators")
    print("  • Access via browser at http://localhost:5000")
    print()
    print("📝 Simple Mode (--simple):")
    print("  • Original single question/answer interface")
    print("  • No conversation history")
    print("  • Minimal interface for quick queries")
    print()
    print("Features Available in All Modes:")
    print("  • Google Drive folder search and PDF extraction")
    print("  • RadiologyAssistant.nl medical research")
    print("  • AI-powered result synthesis")
    print("  • Natural language query processing")

if __name__ == "__main__":
    main()