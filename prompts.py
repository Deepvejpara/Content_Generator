"""Prompt templates for YouTube Content Generator."""

def build_youtube_prompt(
    topic: str,
    target_audience: str,
    tone: str,
    video_length: str,
    content_type: str,
    language: str,
    extra_notes: str = "",
) -> str:
    notes_block = f"Additional instructions: {extra_notes}\n" if extra_notes.strip() else ""

    if content_type == "Full Content Package":
        return f"""You are an expert YouTube strategist and scriptwriter.
Create a complete YouTube content package for the following video idea:

- Topic: {topic}
- Target Audience: {target_audience}
- Tone & Style: {tone}
- Video Length: {video_length}
- Language: {language}
{notes_block}
Structure your response cleanly in Markdown with these sections:
1. **Catchy Titles (5 Options)** - High-CTR, curiosity-driven titles.
2. **Thumbnail Concepts (3 Ideas)** - Visual layout + short bold text overlay (3-5 words max).
3. **Hook (First 15-30 Seconds)** - Attention-grabbing opening script.
4. **Full Video Script / Outline** - Structured with timestamps, talking points, B-roll/visual cues, and a strong CTA.
5. **SEO Video Description** - Engaging summary, timestamps placeholder, and call-to-action.
6. **Tags & Hashtags** - 15 comma-separated SEO tags and 5 relevant hashtags.
"""

    section_map = {
        "Video Titles & Thumbnail Ideas": (
            "Generate 10 high-CTR YouTube video titles and 5 distinct thumbnail concepts "
            "(describing the visual composition and 3-5 word overlay text)."
        ),
        "Video Script (with Hook & CTA)": (
            "Write a complete, engaging YouTube video script including a strong 15-second hook, "
            "structured main sections with B-roll/visual cues, and an outro with a clear call-to-action."
        ),
        "YouTube Shorts / Reels Script": (
            "Write a fast-paced 45-60 second YouTube Shorts script with a 3-second scroll-stopping hook, "
            "punchy pacing, on-screen text cues, and a loopable ending."
        ),
        "SEO Description, Tags & Hashtags": (
            "Write an SEO-optimized YouTube description (with a compelling first two lines, key takeaways, "
            "and CTA), plus 20 comma-separated SEO tags and 5 hashtags."
        ),
    }

    task_instruction = section_map.get(content_type, section_map["Video Script (with Hook & CTA)"])

    return f"""You are an expert YouTube strategist and scriptwriter.
Task: {task_instruction}

Details:
- Topic: {topic}
- Target Audience: {target_audience}
- Tone & Style: {tone}
- Video Length: {video_length}
- Language: {language}
{notes_block}
Format the output cleanly in Markdown.
"""
