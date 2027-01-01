# 🎬 YouTube Content Generator

> Transform a simple video idea into a complete YouTube content package using Generative AI.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20Application-FF4B4B?logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini-8E75B2?logo=googlegemini&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLM%20Inference-F55036)
![Status](https://img.shields.io/badge/Status-Development-orange)

## 📌 Overview

YouTube Content Generator is a Generative AI-powered web application that helps creators generate engaging YouTube content without starting from scratch.

Built with **Python, Streamlit, Google Gemini, and Groq**, the application converts a user's topic, audience, tone, language, and video duration into structured Markdown content.

Users can switch between AI providers, customize their generation requirements, preview results, and download them as Markdown files.

## 🌐 Live Application

Try the deployed **AI-Powered YouTube Content Generator** directly in your browser — no local installation required.

🚀 **[Launch YouTube Content Generator](https://contentgenerator-w6zcyowhkkcx8bo3pj686m.streamlit.app/)**

### What You Can Try

- Generate complete YouTube content packages.
- Create engaging video titles and thumbnail concepts.
- Generate structured video scripts with hooks and CTAs.
- Create YouTube Shorts and Reels scripts.
- Generate SEO descriptions, tags, and hashtags.
- Switch between Google Gemini and Groq AI providers.

**Note:** You may need to provide your own API key through the application's sidebar to generate content.

## ✨ Key Features

- **Dual AI provider:** Switch between Google Gemini and Groq.
- **Model selection:** Select a model from the available provider-specific options.
- **Bring Your Own Key (BYOK):** Enter an API key directly in the sidebar.
- **Environment and secrets support:** Configure API keys using `.env` or Streamlit secrets.
- **Five generation modes:** Generate complete packages or individual content components.
- **Customizable generation:** Configure topic, audience, tone, duration, language, and additional instructions.
- **Prompt engineering:** Dynamically build prompts based on user requirements.
- **Session-based output:** Retain the generated content during the Streamlit session.
- **Markdown export:** Download generated content as `youtube_content.md`.
- **Input validation and error handling:** Handle missing topics, missing API keys, and generation exceptions.

## 🎯 Content Generation Modes

| Mode | Expected output |
|---|---|
| Full Content Package | Titles, thumbnail concepts, hook, script, SEO description, tags and hashtags |
| Video Titles & Thumbnail Ideas | 10 title suggestions and 5 thumbnail concepts |
| Video Script (with Hook & CTA) | Opening hook, structured script, visual cues and call-to-action |
| YouTube Shorts / Reels Script | Short-form script, on-screen cues and loopable ending |
| SEO Description, Tags & Hashtags | SEO description, tags and hashtags |

### Full Content Package

The complete package prompt requests:

1. **5 catchy video titles**
2. **3 thumbnail concepts**
3. **Opening hook**
4. **Full video script or outline**
5. **SEO-optimized description**
6. **15 tags and 5 hashtags**

Thumbnail concepts are text descriptions, not generated image files.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web interface |
| Google Gemini | Generative AI provider |
| Groq | Alternative LLM inference provider |
| google-genai | Gemini Python SDK |
| groq | Groq Python SDK |
| python-dotenv | Environment variable loading |
| Markdown | Output formatting and export |
| Git & GitHub | Version control and source hosting |

## 🔄 Streamlit Application Workflow

The application follows a modular workflow that separates user interaction, prompt construction, AI inference, and output presentation.

```mermaid
flowchart TD
    A[User opens Streamlit application] --> B[Select Gemini or Groq]
    B --> C[Select model and configure API key]
    C --> D[Enter video details]
    D --> E[Click Generate Content]
    E --> F{Topic and API key valid?}
    F -- No --> G[Display validation error]
    F -- Yes --> H[Build dynamic prompt using prompts.py]
    H --> I{Selected AI provider}
    I -- Gemini --> J[Gemini SDK]
    I -- Groq --> K[Groq SDK]
    J --> L[Receive generated text]
    K --> L
    L --> M[Store result in Streamlit session state]
    M --> N[Render Markdown output]
    N --> O[Download youtube_content.md]
    J -. API error .-> P[Display generation error]
    K -. API error .-> P
```

### Step 1 — Select AI Provider

The user selects one of two providers in the Streamlit sidebar:

- Google Gemini
- Groq

The application updates the model selection and API-key settings according to the chosen provider.

### Step 2 — Configure the API Key

The application supports three ways to provide an API key:

1. Enter it manually in the sidebar.
2. Load it from a local `.env` file.
3. Load it from Streamlit secrets.

A manually entered nonempty key takes priority over the configured key. The application displays whether a key is available without intentionally displaying its value.

### Step 3 — Enter Video Requirements

The user customizes the generation request.

| Input | Default / options |
|---|---|
| Video topic | Required user input |
| Content type | Full Content Package by default |
| Target audience | Beginners and tech enthusiasts |
| Tone | Engaging, educational, storytelling, humorous or professional |
| Video length | Shorts, 5–8 min, 8–12 min or 15+ min |
| Language | English by default |
| Additional notes | Optional custom instructions |

### Step 4 — Validate Input

When the user clicks **Generate Content**, the application checks:

- Whether the topic is nonempty.
- Whether an effective API key is available.

If validation fails, an error message is displayed instead of calling the AI provider.

### Step 5 — Construct the Prompt

The application passes the user inputs to `build_youtube_prompt()` in `prompts.py`.

The function selects a task-specific prompt template and incorporates the topic, audience, tone, duration, language, and optional notes.

**Example input:**

```text
Topic: Build a Python AI app in 10 minutes
Audience: Beginners
Tone: Educational & Clear
Duration: 5 - 8 minutes
Content type: Full Content Package
Language: English
```

**Prompt structure:**

```text
Role: Expert YouTube strategist and scriptwriter
Task: Generate the selected content type
Context: Topic, audience, tone and duration
Language: Selected output language
Additional instructions: Optional user notes
Output format: Structured Markdown
```

The exact instructions vary depending on the selected generation mode.

### Step 6 — Generate Content Using an LLM

`llm_client.py` routes the prompt to the selected provider.

#### Google Gemini

```text
Prompt → google-genai SDK → Gemini API → Generated text
```

The application initializes a Gemini client and calls `generate_content()` with the selected model and constructed prompt.

#### Groq

```text
Prompt → Groq SDK → Chat Completions API → Generated text
```

The application sends a system message defining the assistant as a YouTube content strategist, scriptwriter, and SEO specialist, followed by the generated user prompt.

The Groq request uses a temperature of `0.7`.

### Step 7 — Display and Export

After successful generation:

- The returned text is stored in `st.session_state.generated_content`.
- Streamlit renders the output as Markdown.
- The user can preview the generated content.
- The user can download it as `youtube_content.md`.

Session state preserves the latest successful output during Streamlit reruns in the same session. It is not permanent storage.

## 🧩 GitHub Project Architecture

The repository follows a modular Python structure so that the user interface, prompt engineering, and AI-provider logic remain separated.

```mermaid
flowchart LR
    U[User] --> UI[app.py]
    UI --> P[prompts.py]
    P --> T[Task-specific prompt]
    T --> UI
    UI --> C[llm_client.py]
    C --> G[Google Gemini]
    C --> R[Groq]
    G --> C
    R --> C
    C --> UI
    UI --> O[Markdown preview and download]
```

### Module Responsibilities

| File | Responsibility |
|---|---|
| `app.py` | Streamlit UI, user inputs, key lookup, validation, provider routing, output rendering and export |
| `prompts.py` | Dynamic prompt construction and content-specific templates |
| `llm_client.py` | Gemini and Groq SDK integration and model configuration |
| `requirements.txt` | Python dependencies |
| `.env.example` | Example environment variable configuration |
| `.gitignore` | Git exclusion rules |
| `README.md` | Project documentation |

### Why This Architecture?

- **Separation of concerns:** Each module has a clear responsibility.
- **Maintainability:** Prompts can be improved without rewriting the interface.
- **Extensibility:** Additional providers can be integrated through the client layer.
- **Reusability:** Prompt and provider functions can be reused by other interfaces.
- **Debugging:** Errors can be investigated at the UI, prompt, or provider layer.

## 📂 Project Structure

```text
Content_Generator/
│
├── app.py
├── llm_client.py
├── prompts.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 🚀 Installation and Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Deepvejpara/Content_Generator.git
cd Content_Generator
```

### 2. Create a Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```bat
python -m venv venv
venv\Scripts\activate.bat
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

If PowerShell activation is blocked by your execution policy, use Command Prompt activation or invoke `venv\Scripts\python.exe` directly.

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

The repository currently declares:

```text
streamlit>=1.38.0
google-genai>=1.0.0
groq>=0.11.0
python-dotenv>=1.0.1
```

### 4. Configure API Keys (Optional if Using Sidebar BYOK)

Copy `.env.example` to `.env`.

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Add the API keys to `.env`:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
```

API key providers:

- [Google AI Studio](https://aistudio.google.com/)
- [Groq Console](https://console.groq.com/)

Only the selected provider's key is required for a generation request.

### 5. Run the Application

```bash
python -m streamlit run app.py
```

Open the local address displayed in the terminal, typically:

```text
http://localhost:8501
```

## 🤖 AI Model Configuration

The current `llm_client.py` contains the following selectable model IDs.

### Gemini

| Model ID | Role in repository |
|---|---|
| `gemini-2.5-flash` | First sidebar option |
| `gemini-3.5-flash` | Additional selectable option |
| `gemini-3.8-flash` | Additional selectable option |

### Groq

| Model ID | Role in repository |
|---|---|
| `openai/gpt-oss-20b` | First sidebar option |
| `openai/gpt-oss-120b` | Additional selectable option |

> **Compatibility note:** These are the IDs present in the current source code. Their live availability and account access have not been verified. Confirm supported model IDs in the provider's current model catalog before deployment. The Groq helper's fallback default differs from the sidebar model list, although normal UI requests pass the selected model explicitly.

Provider documentation:

- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
- [Groq documentation](https://console.groq.com/docs)

## 💡 Example Usage

**Video topic:**

```text
How to build your first AI-powered Python application
```

**Configuration:**

| Setting | Example |
|---|---|
| Provider | Gemini or Groq |
| Audience | Beginners and tech enthusiasts |
| Tone | Educational & Clear |
| Duration | 5–8 minutes |
| Language | English |
| Content type | Full Content Package |

**Illustrative generated output:**

```markdown
# Video Titles

1. Build Your First AI App with Python
2. Create an AI App in Just 10 Minutes
3. Python Meets Generative AI

# Thumbnail Concept

- Visual: Python logo beside an AI chatbot interface.
- Text overlay: BUILD YOUR AI APP

# Opening Hook

What if you could build your first AI application
without training a machine learning model?

# Main Script

## 00:00 — Introduction
Introduce the project and its expected outcome.

## 01:00 — Environment Setup
Install dependencies and configure an API key.

## 03:00 — Build the Application
Connect the user interface to an LLM.

## Conclusion
Demonstrate the application and encourage viewers to try it.

# Call to Action

Subscribe for more practical AI and Python projects.
```

The example is illustrative; actual content varies with the selected model and prompt.

## ☁️ Streamlit Community Cloud Deployment

### Step 1 — Push the Project to GitHub

Ensure the repository contains:

- `app.py`
- `llm_client.py`
- `prompts.py`
- `requirements.txt`

### Step 2 — Connect the Repository

1. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
2. Sign in with GitHub.
3. Create a new application.
4. Select `Deepvejpara/Content_Generator`.
5. Select the appropriate branch.
6. Set the main file path to `app.py`.

### Step 3 — Configure Secrets (Optional)

For deployment-level API keys, add the following in Streamlit's secrets settings:

```toml
GEMINI_API_KEY = "your_gemini_api_key"
GROQ_API_KEY = "your_groq_api_key"
```

Alternatively, users can enter their own keys through the sidebar.

### Step 4 — Deploy

Deploy the application and share the resulting public URL once available.

**Security recommendations:**

- Never commit `.env` or real API keys.
- Keep `.env.example` limited to placeholders.
- Avoid sharing credentials in screenshots or logs.
- For a public BYOK deployment, consider preventing shared fallback credentials from being exposed to untrusted users.

## ⚠️ Troubleshooting

| Problem | Possible solution |
|---|---|
| Missing API key | Enter the selected provider's key or configure `.env` / secrets |
| Empty topic | Enter a nonempty video topic |
| Model not found | Verify the model ID and account access with the provider |
| Invalid API key | Check the key and selected provider |
| Rate limit or quota error | Check provider quota and retry later |
| Dependency error | Activate the correct environment and reinstall requirements |
| PowerShell activation blocked | Use Command Prompt activation or the virtual environment's Python executable |
| Generation failed | Review the displayed exception and provider configuration |
| Empty generated response | Retry or inspect the provider response and model compatibility |

## 🔮 Future Improvements

- [ ] Add persistent generation history.
- [ ] Support regeneration of individual sections.
- [ ] Add editable output before downloading.
- [ ] Add PDF and DOCX export.
- [ ] Integrate additional LLM providers.
- [ ] Add dedicated model availability checks.
- [ ] Add automated tests for prompt templates and provider responses.
- [ ] Add multilingual interface support.
- [ ] Integrate actual thumbnail image generation.
- [ ] Add prompt presets for different creator niches.
- [ ] Add token usage and estimated cost information where supported.
- [ ] Add a deployed application link and demonstration video.

These are proposed improvements, not existing features.

## 🎓 Learning Outcomes

This project demonstrates practical experience with:

- Generative AI application development.
- LLM API integration.
- Multi-provider AI architecture.
- Dynamic prompt engineering.
- Python modular programming.
- Interactive Streamlit development.
- Environment variable and API-key management.
- Session-state handling.
- Markdown rendering and export.

## 👨‍💻 Author

**Deep Vejpara**

- GitHub: [@Deepvejpara](https://github.com/Deepvejpara)
- LinkedIn: [Deep Vejpara](https://www.linkedin.com/in/deepvejpara/)

---

<p align="center">
  Built with Python, Streamlit, Gemini and Groq.
  <br>
  Turn ideas into content with Generative AI.
</p>
