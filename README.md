# Agentic Framework for Google Drive PDF Search and RadiologyAssistant.nl Integration

An intelligent agentic framework that searches Google Drive folders for PDFs based on user prompts and combines the content with relevant medical information from RadiologyAssistant.nl.

## Features

- **Smart Google Drive Search**: Automatically finds relevant folders based on your prompts
- **PDF Content Extraction**: Reads and processes PDF content from selected folders
- **Medical Content Integration**: Searches RadiologyAssistant.nl for related medical information
- **AI-Powered Coordination**: Uses LangChain agents to intelligently combine results from both sources
- **Natural Language Interface**: Simple text-based queries for complex multi-source searches

## Setup

### Prerequisites

1. Python 3.8 or higher
2. Google Cloud Console account
3. OpenAI API key

### Installation

1. Clone or download this project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up Google Drive API**:
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select an existing one
   - Enable the Google Drive API
   - Create OAuth 2.0 credentials
   - Download `credentials.json` and place it in the project root

4. **Set up OpenAI API**:
   - Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
   - Set the environment variable: `OPENAI_API_KEY=your_key_here`
   - Or enter it when prompted by the application

## Usage

1. Run the application:
   ```bash
   python main.py
   ```

2. On first run, authenticate with Google Drive (browser will open)

3. Enter your queries in natural language:
   - "Find information about chest X-rays in my radiology folder"
   - "Search for CT scan protocols and related medical information"
   - "Look for MRI safety documents in my safety folder"

## Project Structure

```
drive-extraction-search-web/
├── agentic_framework.py      # Main agent coordination logic
├── config.py                 # Configuration settings
├── google_drive_tool.py      # Google Drive API integration
├── radiology_search_tool.py  # RadiologyAssistant.nl scraping
├── main.py                   # Application entry point
├── setup_guide.py           # Setup instructions
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## How It Works

1. **Query Processing**: The agent receives your natural language query
2. **Drive Search**: Searches Google Drive folders using keyword matching
3. **PDF Extraction**: Reads content from relevant PDFs in the selected folder
4. **Medical Search**: Searches RadiologyAssistant.nl for related medical information
5. **Result Synthesis**: Combines and presents information from both sources

## Dependencies

- `google-api-python-client`: Google Drive API access
- `PyPDF2`: PDF content extraction
- `requests` & `beautifulsoup4`: Web scraping
- `langchain` & `langchain-openai`: AI agent framework
- `openai`: OpenAI API integration

## Security Notes

- `credentials.json`: Keep this file secure and don't commit to version control
- `token.json`: Auto-generated OAuth token, also keep secure
- OpenAI API keys: Store securely as environment variables

## Customization

- Modify folder matching logic in `GoogleDriveTool.find_relevant_folder()`
- Adjust web scraping selectors in `RadiologySearchTool` for different websites
- Enhance the agent prompts in `AgenticFramework.process_query()`

## Troubleshooting

- **Authentication Issues**: Delete `token.json` and re-authenticate
- **PDF Reading Errors**: Check PDF file permissions and format compatibility
- **Web Scraping Issues**: Website structure changes may require selector updates
- **API Errors**: Verify API keys and rate limits