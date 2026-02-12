from typing import List, Dict, Optional
import openai
from google_drive_tool import GoogleDriveTool
from radiology_search_tool import RadiologySearchTool
from config import config

class AgenticFramework:
    def __init__(self):
        if not config.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY environment variable is required")
        
        self.drive_tool = GoogleDriveTool()
        self.radiology_tool = RadiologySearchTool()
        
        # Set up OpenAI client
        openai.api_key = config.OPENAI_API_KEY
    
    def search_google_drive(self, query: str) -> str:
        """Search Google Drive and return PDF content"""
        try:
            # Find relevant folder
            folder_id = self.drive_tool.find_relevant_folder(query)
            if not folder_id:
                return "No relevant folder found in Google Drive"
            
            # Get PDFs in folder
            pdfs = self.drive_tool.get_pdfs_in_folder(folder_id)
            if not pdfs:
                return "No PDF files found in the selected folder"
            
            # Read content from all PDFs
            all_content = ""
            for pdf in pdfs[:3]:  # Limit to first 3 PDFs to avoid token limits
                content = self.drive_tool.read_pdf_content(pdf['id'])
                all_content += f"\n=== Content from {pdf['name']} ===\n{content}\n"
            
            return all_content
        except Exception as e:
            return f"Error searching Google Drive: {str(e)}"
    
    def search_radiology_assistant(self, query: str) -> str:
        """Search RadiologyAssistant.nl for content"""
        try:
            results = self.radiology_tool.search_content(query)
            if not results:
                return "No relevant content found on RadiologyAssistant.nl"
            
            # Get detailed content from top results
            detailed_content = ""
            for result in results[:2]:  # Get content from top 2 results
                page_content = self.radiology_tool.get_page_content(result['url'])
                detailed_content += f"\n=== {result['title']} ===\n"
                detailed_content += f"URL: {result['url']}\n"
                detailed_content += f"Content: {page_content[:1000]}...\n"  # Limit content length
            
            return detailed_content
        except Exception as e:
            return f"Error searching RadiologyAssistant.nl: {str(e)}"
    
    def process_query(self, prompt: str) -> str:
        """Process user query using the agentic framework"""
        try:
            print("Step 1: Searching Google Drive...")
            drive_results = self.search_google_drive(prompt)
            
            print("Step 2: Searching RadiologyAssistant.nl...")
            radiology_results = self.search_radiology_assistant(prompt)
            
            print("Step 3: Combining results with AI...")
            
            # Use OpenAI to combine and summarize the results
            combined_prompt = f"""
            Based on the user query: "{prompt}"
            
            I found the following information from Google Drive:
            {drive_results}
            
            And the following information from RadiologyAssistant.nl:
            {radiology_results}
            
            Please provide a comprehensive summary that combines relevant information from both sources, 
            focusing on answering the user's query. If there are contradictions, mention them. 
            If additional context is needed, suggest what the user might want to explore further.
            """
            
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful medical research assistant that combines information from multiple sources."},
                    {"role": "user", "content": combined_prompt}
                ],
                max_tokens=1500,
                temperature=0.3
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"Error processing query: {str(e)}"