import os
from agentic_framework import AgenticFramework

def main():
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

if __name__ == "__main__":
    main()