import requests
from bs4 import BeautifulSoup
from typing import List, Dict
from urllib.parse import urljoin, quote
from config import config

class RadiologySearchTool:
    def __init__(self):
        self.base_url = config.RADIOLOGY_ASSISTANT_BASE_URL
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def search_content(self, query: str) -> List[Dict]:
        """Search for content on RadiologyAssistant.nl"""
        try:
            # Construct search URL
            search_url = f"{self.base_url}/search"
            params = {'q': query}
            
            response = self.session.get(search_url, params=params)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            results = []
            
            # Parse search results (adjust selectors based on actual website structure)
            search_results = soup.find_all('div', class_='search-result')  # Adjust selector
            
            for result in search_results:
                title_elem = result.find('h3') or result.find('a')
                link_elem = result.find('a')
                snippet_elem = result.find('p') or result.find('div', class_='snippet')
                
                if title_elem and link_elem:
                    results.append({
                        'title': title_elem.get_text().strip(),
                        'url': urljoin(self.base_url, link_elem.get('href')),
                        'snippet': snippet_elem.get_text().strip() if snippet_elem else ''
                    })
            
            return results
        except Exception as error:
            print(f'Error searching RadiologyAssistant: {error}')
            return []
    
    def get_page_content(self, url: str) -> str:
        """Get full content from a specific page"""
        try:
            response = self.session.get(url)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove unwanted elements
            for element in soup(['script', 'style', 'nav', 'header', 'footer']):
                element.decompose()
            
            # Extract main content (adjust selector based on website structure)
            main_content = soup.find('main') or soup.find('article') or soup.find('div', class_='content')
            
            if main_content:
                return main_content.get_text().strip()
            else:
                return soup.get_text().strip()
                
        except Exception as error:
            print(f'Error fetching page content: {error}')
            return ""