"""Unified client wrapper for Gemini (google-genai) and Groq APIs."""

from google import genai
from groq import Groq

GEMINI_MODELS = [
    "gemini-2.5-flash",
    "gemini-3.5-flash",
    "gemini-3.8-flash",
]

GROQ_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
]


def generate_with_gemini(prompt: str, api_key: str, model: str = "gemini-2.5-flash") -> str:
    """Generate text using Google Gemini via the google-genai SDK."""
    if not api_key:
        raise ValueError("Gemini API key is missing. Add it in the sidebar or .env file.")
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=model,
        contents=prompt,
    )
    return response.text or ""


def generate_with_groq(prompt: str, api_key: str, model: str = "llama-3.3-70b-versatile") -> str:
    """Generate text using Groq via the official groq Python SDK."""
    if not api_key:
        raise ValueError("Groq API key is missing. Add it in the sidebar or .env file.")
    client = Groq(api_key=api_key)
    completion = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are an expert YouTube content strategist, scriptwriter, and SEO specialist.",
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0.7,
    )
    return completion.choices[0].message.content or ""
