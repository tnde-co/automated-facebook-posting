# Setup Guide

Follow these steps to set up the automated Facebook posting system.

## Prerequisites

1. **Python 3.8+**: Ensure you have Python installed.
2. **Google Gemini API Key**: Get a free API key from [Google AI Studio](https://aistudio.google.com/).
3. **Buffer Account**: Sign up at [Buffer](https://buffer.com/).
4. **Buffer Developer App**:
   - Go to the [Buffer Developers](https://buffer.com/developers) page.
   - Create a new app to get your `Client ID` and `Client Secret`.
   - Generate an `Access Token` for your account.
5. **Buffer Profile ID**:
   - Use the `src/buffer_poster.py` script (uncomment the example usage) to list your profiles and find the ID for your Facebook Page.

## Installation

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd <repo-name>
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure settings:
   - Open `config/settings.json`.
   - Replace the placeholders with your actual API keys and Profile ID.

## Running the Automation

You can run the script manually:
```bash
python src/main.py
```

### Scheduled Execution (GitHub Actions)

The repository includes a GitHub Actions workflow in `.github/workflows/main.yml` that can run the script on a schedule (e.g., twice daily).

1. Go to your GitHub repository settings.
2. Navigate to **Secrets and variables > Actions**.
3. Add the following secrets:
   - `GEMINI_API_KEY`
   - `BUFFER_ACCESS_TOKEN`
   - `BUFFER_PROFILE_ID`

The workflow will automatically use these secrets to run the script.

## Customization

- **Writing Style**: You can refine the prompt in `src/content_generator.py` to further tune the Khalid Farhan style.
- **News Sources**: Add more URLs to the `sources` list in `src/news_scraper.py`.
