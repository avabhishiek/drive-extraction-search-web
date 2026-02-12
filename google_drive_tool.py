import os
import pickle
from typing import List, Dict, Optional
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import PyPDF2
import io
from config import config

class GoogleDriveTool:
    def __init__(self):
        self.service = self._authenticate()
    
    def _authenticate(self):
        """Authenticate with Google Drive API"""
        creds = None
        
        if os.path.exists(config.GOOGLE_TOKEN_PATH):
            with open(config.GOOGLE_TOKEN_PATH, 'rb') as token:
                creds = pickle.load(token)
        
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    config.GOOGLE_CREDENTIALS_PATH, config.SCOPES)
                creds = flow.run_local_server(port=0)
            
            with open(config.GOOGLE_TOKEN_PATH, 'wb') as token:
                pickle.dump(creds, token)
        
        return build('drive', 'v3', credentials=creds)
    
    def search_folders(self, query: str) -> List[Dict]:
        """Search for folders in Google Drive based on query"""
        try:
            results = self.service.files().list(
                q=f"mimeType='application/vnd.google-apps.folder' and name contains '{query}'",
                fields="files(id, name, parents)"
            ).execute()
            
            folders = results.get('files', [])
            return folders
        except HttpError as error:
            print(f'An error occurred: {error}')
            return []
    
    def get_pdfs_in_folder(self, folder_id: str) -> List[Dict]:
        """Get all PDF files in a specific folder"""
        try:
            results = self.service.files().list(
                q=f"'{folder_id}' in parents and mimeType='application/pdf'",
                fields="files(id, name, size)"
            ).execute()
            
            pdfs = results.get('files', [])
            return pdfs
        except HttpError as error:
            print(f'An error occurred: {error}')
            return []
    
    def read_pdf_content(self, file_id: str) -> str:
        """Read content from a PDF file"""
        try:
            request = self.service.files().get_media(fileId=file_id)
            file_content = io.BytesIO()
            
            downloader = request.execute()
            file_content.write(downloader)
            file_content.seek(0)
            
            pdf_reader = PyPDF2.PdfReader(file_content)
            content = ""
            
            for page in pdf_reader.pages:
                content += page.extract_text() + "\n"
            
            return content.strip()
        except Exception as error:
            print(f'Error reading PDF: {error}')
            return ""
    
    def find_relevant_folder(self, prompt: str) -> Optional[str]:
        """Find the most relevant folder based on the prompt"""
        # Get all folders
        all_folders = self.service.files().list(
            q="mimeType='application/vnd.google-apps.folder'",
            fields="files(id, name)"
        ).execute().get('files', [])
        
        # Simple keyword matching - you can enhance this with AI
        prompt_lower = prompt.lower()
        best_match = None
        best_score = 0
        
        for folder in all_folders:
            folder_name_lower = folder['name'].lower()
            # Count matching words
            score = sum(1 for word in prompt_lower.split() if word in folder_name_lower)
            if score > best_score:
                best_score = score
                best_match = folder
        
        return best_match['id'] if best_match else None