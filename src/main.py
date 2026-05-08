import os
import json
from news_scraper import NewsScraper
from content_generator import ContentGenerator
from buffer_poster import BufferPoster

def main():
    # Load configuration
    with open('config/settings.json', 'r') as f:
        config = json.load(f)

    # Initialize components
    scraper = NewsScraper()
    generator = ContentGenerator(api_key=config['GEMINI_API_KEY'])
    poster = BufferPoster(access_token=config['BUFFER_ACCESS_TOKEN'])

    # 1. Fetch latest news
    print("Fetching latest news...")
    updates = scraper.fetch_latest_updates()

    if not updates:
        print("No new updates found.")
        return

    # 2. Generate and post for each update (or a selection)
    for update in updates[:2]: # Limit to 2 posts per run
        print(f"Generating post for update from {update['source']}...")
        post_content = generator.generate_post(update['text'])
        
        print("Scheduling post to Buffer...")
        result = poster.create_update(
            profile_id=config['BUFFER_PROFILE_ID'],
            text=post_content
        )
        print(f"Result: {result}")

if __name__ == "__main__":
    main()
