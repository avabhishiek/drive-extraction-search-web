"""
Setup Instructions for the Agentic Framework

1. Install required packages:
   pip install -r requirements.txt

2. Set up Google Drive API:
   - Go to Google Cloud Console (https://console.cloud.google.com/)
   - Create a new project or select existing one
   - Enable Google Drive API
   - Create credentials (OAuth 2.0 client ID)
   - Download credentials.json file and place in project root

3. Set up OpenAI API:
   - Get your OpenAI API key from https://platform.openai.com/api-keys
   - Set environment variable: OPENAI_API_KEY=your_key_here
   - Or enter it when prompted by the application

4. First run will require Google authentication:
   - Browser will open for Google sign-in
   - Grant permissions to access Google Drive
   - token.json will be created automatically

5. Run the application:
   python main.py

6. Example usage:
   - "Find information about chest X-rays in my radiology folder"
   - "Search for CT scan protocols and related medical information"
   - "Look for MRI safety documents in my safety folder"
"""

def print_setup_guide():
    print(__doc__)

if __name__ == "__main__":
    print_setup_guide()