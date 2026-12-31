"""Streamlit YouTube Content Generator powered by Gemini and Groq."""

import os
import streamlit as st
from dotenv import load_dotenv

from llm_client import (
    GEMINI_MODELS,
    GROQ_MODELS,
    generate_with_gemini,
    generate_with_groq,
)
from prompts import build_youtube_prompt

load_dotenv()

st.set_page_config(
    page_title="YouTube Content Generator",
    page_icon="🎬",
    layout="wide",
)


def get_secret_or_env(key_name: str) -> str:
    """Safely fetch API key from Streamlit secrets or environment variables."""
    try:
        if key_name in st.secrets:
            return st.secrets[key_name]
    except Exception:
        pass
    return os.getenv(key_name, "")


st.title("🎬 YouTube Content Generator")
st.caption("Generate scripts, titles, thumbnails, and SEO metadata using Gemini or Groq.")

with st.sidebar:
    st.header("⚙️ Model & API Settings")
    provider = st.radio("Select AI Provider", ["Gemini", "Groq"], horizontal=True)

    if provider == "Gemini":
        model_name = st.selectbox("Gemini Model", GEMINI_MODELS, index=0)
        default_key = get_secret_or_env("GEMINI_API_KEY")
        api_key = st.text_input(
            "Gemini API Key (BYOK)",
            value="",
            type="password",
            placeholder="Paste key or leave blank to use .env/secrets",
            help="Get a free key from Google AI Studio (aistudio.google.com).",
        )
        effective_key = api_key.strip() or default_key
    else:
        model_name = st.selectbox("Groq Model", GROQ_MODELS, index=0)
        default_key = get_secret_or_env("GROQ_API_KEY")
        api_key = st.text_input(
            "Groq API Key (BYOK)",
            value="",
            type="password",
            placeholder="Paste key or leave blank to use .env/secrets",
            help="Get a free key from Groq Console (console.groq.com).",
        )
        effective_key = api_key.strip() or default_key

    if effective_key:
        st.success(f"{provider} API key ready.")
    else:
        st.warning(f"Enter your {provider} API key above or set it in `.env`.")

col1, col2 = st.columns([1, 1.4], gap="large")

with col1:
    st.subheader("📝 Video Details")
    topic = st.text_area(
        "Video Topic / Idea *",
        placeholder="e.g., How to build a Python AI app in 10 minutes",
        height=100,
    )
    content_type = st.selectbox(
        "What do you want to generate?",
        [
            "Full Content Package",
            "Video Titles & Thumbnail Ideas",
            "Video Script (with Hook & CTA)",
            "YouTube Shorts / Reels Script",
            "SEO Description, Tags & Hashtags",
        ],
    )
    target_audience = st.text_input(
        "Target Audience",
        value="Beginners and tech enthusiasts",
    )
    tone = st.selectbox(
        "Tone & Style",
        ["Engaging & Energetic", "Educational & Clear", "Storytelling", "Humorous", "Professional"],
    )
    video_length = st.selectbox(
        "Target Video Length",
        ["Under 60 seconds (Shorts)", "5 - 8 minutes", "8 - 12 minutes", "15+ minutes"],
        index=1,
    )
    language = st.text_input("Output Language", value="English")
    extra_notes = st.text_area(
        "Additional Notes (Optional)",
        placeholder="e.g., Mention a free GitHub repo link in the description.",
        height=80,
    )

    generate_btn = st.button("🚀 Generate Content", type="primary", use_container_width=True)

with col2:
    st.subheader("✨ Generated Output")
    if "generated_content" not in st.session_state:
        st.session_state.generated_content = ""

    if generate_btn:
        if not topic.strip():
            st.error("Please enter a video topic first.")
        elif not effective_key:
            st.error(f"Please provide a {provider} API key in the sidebar or `.env` file.")
        else:
            prompt = build_youtube_prompt(
                topic=topic.strip(),
                target_audience=target_audience.strip(),
                tone=tone,
                video_length=video_length,
                content_type=content_type,
                language=language.strip() or "English",
                extra_notes=extra_notes,
            )
            with st.spinner(f"Generating with {provider} ({model_name})..."):
                try:
                    if provider == "Gemini":
                        result = generate_with_gemini(prompt, effective_key, model_name)
                    else:
                        result = generate_with_groq(prompt, effective_key, model_name)
                    st.session_state.generated_content = result
                except Exception as e:
                    st.error(f"Generation failed: {e}")

    if st.session_state.generated_content:
        st.markdown(st.session_state.generated_content)
        st.download_button(
            label="📥 Download as Markdown (.md)",
            data=st.session_state.generated_content,
            file_name="youtube_content.md",
            mime="text/markdown",
            use_container_width=True,
        )
    else:
        st.info("Fill in your video details on the left and click **Generate Content**.")
