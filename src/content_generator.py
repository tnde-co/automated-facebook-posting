import os
import google.generativeai as genai
from typing import List

class ContentGenerator:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')

    def generate_post(self, news_context: str) -> str:
        prompt = f"""
        You are an expert content creator writing for a Bangladeshi audience in the UK. 
        Your task is to write a long-form Facebook post about the following immigration update:
        
        CONTEXT:
        {news_context}
        
        STYLE GUIDELINES (Khalid Farhan Style):
        1. Tone: Accessible Mentor. Conversational, authoritative, yet relatable. Use "apni" (polite) or "tumi" (familiar) as appropriate for a community feel.
        2. Hook: Start with a relatable pain point, a big question, or a "did you know" fact. Capture attention immediately.
        3. Structure: 
           - Identify the problem or the big change.
           - Explain the "Why" and the "So What?" (What does this mean for the reader?).
           - Use a logical, layered structure (e.g., 3 key points, or a step-by-step journey).
           - Use data and facts to anchor your points. Mention specific figures or credible sources if available.
        4. Language: Bengali (Bangla). Use simple, modern Bengali. It's okay to use English technical terms (e.g., "Visa," "Settlement," "ILR," "Points-based system") as they are common in the community.
        5. Localization: Use contextual examples or metaphors that a Bangladeshi immigrant in the UK would understand.
        6. Call to Action: End with an encouraging summary or a specific action the reader should take.
        
        POST FORMAT:
        - Long-form (at least 300-500 words).
        - Use emojis sparingly but effectively to break up text.
        - Use bullet points or numbered lists for clarity.
        
        Write the post now in Bengali:
        """
        
        response = self.model.generate_content(prompt)
        return response.text

if __name__ == "__main__":
    # Example usage
    # generator = ContentGenerator(api_key="YOUR_GEMINI_API_KEY")
    # print(generator.generate_post("UK government announces new salary threshold for Skilled Worker visas."))
    pass
