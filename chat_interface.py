import os
import sys
import json
from datetime import datetime
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict
from agentic_framework import AgenticFramework

@dataclass
class ChatMessage:
    role: str  # 'user' or 'assistant'
    content: str
    timestamp: str
    sources: Optional[List[str]] = None
    
class ChatSession:
    def __init__(self, session_file: str = "chat_history.json"):
        self.session_file = session_file
        self.messages: List[ChatMessage] = []
        self.framework = None
        self.load_session()
    
    def load_session(self):
        """Load previous chat session if exists"""
        if os.path.exists(self.session_file):
            try:
                with open(self.session_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.messages = [
                        ChatMessage(**msg) for msg in data.get('messages', [])
                    ]
                print(f"📚 Loaded {len(self.messages)} previous messages")
            except Exception as e:
                print(f"⚠️  Could not load chat history: {e}")
    
    def save_session(self):
        """Save current chat session"""
        try:
            data = {
                'messages': [asdict(msg) for msg in self.messages],
                'last_updated': datetime.now().isoformat()
            }
            with open(self.session_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"⚠️  Could not save chat history: {e}")
    
    def add_message(self, role: str, content: str, sources: Optional[List[str]] = None):
        """Add a message to the conversation"""
        message = ChatMessage(
            role=role,
            content=content,
            timestamp=datetime.now().isoformat(),
            sources=sources
        )
        self.messages.append(message)
        self.save_session()
    
    def get_conversation_context(self, max_messages: int = 5) -> str:
        """Get recent conversation context for the AI"""
        recent_messages = self.messages[-max_messages:] if len(self.messages) > max_messages else self.messages
        
        context = "Previous conversation context:\n"
        for msg in recent_messages:
            context += f"{msg.role.upper()}: {msg.content[:200]}{'...' if len(msg.content) > 200 else ''}\n"
        
        return context
    
    def clear_history(self):
        """Clear conversation history"""
        self.messages = []
        if os.path.exists(self.session_file):
            os.remove(self.session_file)
        print("🗑️  Chat history cleared!")

class InteractiveChatInterface:
    def __init__(self):
        self.chat_session = ChatSession()
        self.framework = None
        self.setup_framework()
    
    def setup_framework(self):
        """Initialize the agentic framework"""
        try:
            print("🤖 Initializing Agentic Framework...")
            self.framework = AgenticFramework()
            print("✅ Framework ready!")
        except ValueError as e:
            print(f"❌ Error: {e}")
            print("Please set your OPENAI_API_KEY environment variable or enter it when prompted.")
            api_key = input("Enter your OpenAI API key: ")
            os.environ["OPENAI_API_KEY"] = api_key
            try:
                self.framework = AgenticFramework()
                print("✅ Framework ready!")
            except Exception as e:
                print(f"❌ Failed to initialize framework: {e}")
                sys.exit(1)
    
    def print_welcome(self):
        """Print welcome message and instructions"""
        print("=" * 80)
        print("🔍 AGENTIC FRAMEWORK - INTERACTIVE CHAT")
        print("=" * 80)
        print("Welcome to your intelligent Google Drive & Medical Research Assistant!")
        print()
        print("🎯 What I can help you with:")
        print("   • Search Google Drive folders for PDFs based on your description")
        print("   • Extract and analyze content from your PDF documents")
        print("   • Find related medical information from RadiologyAssistant.nl")
        print("   • Provide comprehensive answers combining both sources")
        print()
        print("💡 Example queries:")
        print('   • "Find chest X-ray protocols in my radiology folder"')
        print('   • "What are the latest MRI safety guidelines for cardiac patients?"')
        print('   • "Search for CT imaging techniques and related procedures"')
        print()
        print("🎮 Commands:")
        print("   • Type 'quit' or 'exit' to end the session")
        print("   • Type 'clear' to clear conversation history")
        print("   • Type 'history' to view recent conversations")
        print("   • Type 'help' for this message")
        print("=" * 80)
        
        if self.chat_session.messages:
            print(f"📚 Continuing previous conversation ({len(self.chat_session.messages)} messages)")
            self.show_recent_history(3)
        print()
    
    def show_recent_history(self, count: int = 5):
        """Show recent conversation history"""
        recent = self.chat_session.messages[-count:] if len(self.chat_session.messages) > count else self.chat_session.messages
        
        if not recent:
            print("📝 No conversation history yet.")
            return
        
        print(f"📋 Recent conversation (last {len(recent)} messages):")
        print("-" * 60)
        
        for msg in recent:
            timestamp = datetime.fromisoformat(msg.timestamp).strftime("%H:%M")
            icon = "🧑" if msg.role == "user" else "🤖"
            
            print(f"{icon} [{timestamp}] {msg.role.upper()}:")
            
            # Print content with proper wrapping
            content_lines = msg.content.split('\n')
            for line in content_lines:
                if len(line) <= 70:
                    print(f"    {line}")
                else:
                    # Word wrap long lines
                    words = line.split()
                    current_line = "    "
                    for word in words:
                        if len(current_line + word) <= 70:
                            current_line += word + " "
                        else:
                            print(current_line.rstrip())
                            current_line = "    " + word + " "
                    if current_line.strip():
                        print(current_line.rstrip())
            
            if msg.sources:
                print(f"    📚 Sources: {', '.join(msg.sources)}")
            print()
        
        print("-" * 60)
    
    def process_command(self, user_input: str) -> bool:
        """Process special commands. Returns True if command was handled."""
        command = user_input.lower().strip()
        
        if command in ['quit', 'exit', 'bye']:
            print("👋 Thanks for using the Agentic Framework! Goodbye!")
            return True
        
        elif command == 'clear':
            self.chat_session.clear_history()
            return False
        
        elif command == 'history':
            self.show_recent_history(10)
            return False
        
        elif command in ['help', '?']:
            self.print_welcome()
            return False
        
        return False
    
    def format_response(self, response: str) -> str:
        """Format the AI response for better readability"""
        # Add some visual formatting
        formatted = response.replace('\n\n', '\n│\n')
        formatted = formatted.replace('**', '•')
        return formatted
    
    def simulate_streaming_response(self, response: str):
        """Simulate streaming response for better UX"""
        import time
        
        print("🤖 Assistant:", end=" ", flush=True)
        
        # Split into words and print with small delay
        words = response.split(' ')
        line_length = 0
        
        for i, word in enumerate(words):
            print(word, end=" ", flush=True)
            line_length += len(word) + 1
            
            # Add newline if line gets too long
            if line_length > 70 and '\n' not in word:
                print()
                line_length = 0
            
            # Small delay for streaming effect (adjust as needed)
            time.sleep(0.05)
        
        print("\n")
    
    def run(self):
        """Main chat loop"""
        self.print_welcome()
        
        while True:
            try:
                # Get user input with nice prompt
                print("🧑 You:", end=" ")
                user_input = input().strip()
                
                if not user_input:
                    continue
                
                # Handle special commands
                if self.process_command(user_input):
                    break
                
                # Add user message to history
                self.chat_session.add_message("user", user_input)
                
                # Show processing indicator
                print("🔄 Processing your request...")
                print("   📂 Searching Google Drive...")
                print("   🌐 Searching RadiologyAssistant.nl...")
                print("   🧠 Analyzing and combining results...")
                print()
                
                # Get AI response with conversation context
                context = self.chat_session.get_conversation_context()
                enhanced_prompt = f"{context}\n\nCurrent query: {user_input}"
                
                response = self.framework.process_query(enhanced_prompt)
                
                # Format and display response
                formatted_response = self.format_response(response)
                self.simulate_streaming_response(formatted_response)
                
                # Add assistant response to history
                sources = ["Google Drive PDFs", "RadiologyAssistant.nl"]
                self.chat_session.add_message("assistant", response, sources)
                
                print("-" * 80)
                print()
                
            except KeyboardInterrupt:
                print("\n\n👋 Session interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error occurred: {e}")
                print("Please try again or type 'quit' to exit.")
                print()

def main():
    """Entry point for the interactive chat"""
    chat = InteractiveChatInterface()
    chat.run()

if __name__ == "__main__":
    main()