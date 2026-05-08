# Automated Facebook Posting for Bangladeshi Immigrants in UK

This repository contains the necessary code and configurations to automate Facebook page posting for Bangladeshi immigrants in the UK. The system will generate regular updates on immigration news, laws, opportunities, and community news in Bengali, styled after Khalid Farhan's writing, and schedule them via Buffer API.

## Project Structure

```
.github/
  workflows/
    main.yml  # GitHub Actions for scheduled execution
config/
  settings.json # API keys, Facebook page ID, Buffer profile ID, niche keywords, etc.
  prompts.py    # AI prompts for content generation
src/
  __init__.py
  main.py       # Main script to orchestrate content generation and posting
  content_generator.py # Handles AI content generation (Gemini, ChatGPT)
  news_scraper.py      # Scrapes UK immigration news (GOV.UK, Free Movement, etc.)
  buffer_poster.py     # Interacts with Buffer API for scheduling posts
  translator.py        # Handles English to Bengali translation (if needed)
  style_analyzer.py    # (Optional) Script to analyze writing style
tests/
  test_content_generator.py
  test_buffer_poster.py
.gitignore
README.md
SETUP.md
requirements.txt
```

## Setup and Usage

Detailed instructions for setting up the environment, configuring API keys, and running the automation will be provided in a separate `SETUP.md` file.
