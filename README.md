# YouTube Content Generator (Gemini + Groq + Streamlit)

A lightweight Streamlit web application that generates YouTube titles, thumbnail concepts, scripts, Shorts scripts, and SEO metadata using **Google Gemini** (`google-genai`) and **Groq** (`groq`).

## Features
- **Dual Provider Support:** Switch between Google Gemini and Groq models in one click.
- **BYOK & Secure Secrets:** Enter your API key directly in the sidebar (Bring Your Own Key) or load it safely via `.env` / Streamlit `secrets.toml`.
- **Multiple Output Modes:** Full Content Package, Titles & Thumbnails, Full Script, YouTube Shorts Script, or SEO Description & Tags.
- **Export:** Download generated content directly as a `.md` file.

## Setup & Run

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API keys (optional if entering via sidebar):**
   Copy `.env.example` to `.env` and add your keys:
   ```env
   GEMINI_API_KEY=your_gemini_key
   GROQ_API_KEY=your_groq_key
   ```

3. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```
