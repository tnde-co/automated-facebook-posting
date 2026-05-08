import requests
from bs4 import BeautifulSoup
from typing import List, Dict

class NewsScraper:
    def __init__(self):
        self.sources = [
            {"name": "GOV.UK Immigration Rules", "url": "https://www.gov.uk/guidance/immigration-rules/updates"},
            {"name": "Free Movement", "url": "https://freemovement.org.uk/"}
        ]

    def fetch_latest_updates(self) -> List[Dict]:
        updates = []
        for source in self.sources:
            try:
                response = requests.get(source["url"])
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'html.parser')
                    # Basic scraping logic - can be refined for specific sources
                    if "gov.uk" in source["url"]:
                        # Example for GOV.UK
                        content = soup.find('div', class_='gem-c-govspeak')
                        if content:
                            updates.append({
                                "source": source["name"],
                                "text": content.get_text()[:2000] # Limit context size
                            })
                    else:
                        # Example for Free Movement
                        articles = soup.find_all('article')
                        for article in articles[:3]:
                            updates.append({
                                "source": source["name"],
                                "text": article.get_text()[:1000]
                            })
            except Exception as e:
                print(f"Error fetching from {source['name']}: {e}")
        return updates

if __name__ == "__main__":
    # scraper = NewsScraper()
    # print(scraper.fetch_latest_updates())
    pass
