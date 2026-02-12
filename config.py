import os
from dataclasses import dataclass
from typing import Optional

@dataclass
class Config:
    # Google Drive API
    GOOGLE_CREDENTIALS_PATH: str = "credentials.json"
    GOOGLE_TOKEN_PATH: str = "token.json"
    
    # OpenAI API
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    
    # Scopes for Google Drive API
    SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
    
    # RadiologyAssistant base URL
    RADIOLOGY_ASSISTANT_BASE_URL = "https://radiologyassistant.nl"

config = Config()