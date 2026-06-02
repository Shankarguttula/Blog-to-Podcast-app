# 📰 ➡️ 🎙️ Blog to Podcast Agent

Turn any blog post into a ready-to-listen podcast episode. Paste a URL, click
**Generate Podcast**, then play or download the audio.

Built with **Streamlit**, and powered by:

- **Firecrawl** — scrapes the blog content from the URL
- **GPT-5.4 mini** (OpenAI) — summarizes it into a conversational podcast script
- **ElevenLabs** — turns the script into natural-sounding audio

---

## ✨ Features

- Clean, modern single-page interface (teal/amber theme)
- Paste a blog URL and generate an episode in seconds
- Choice of narrator voices (via ElevenLabs presets)
- Adjustable episode length
- In-browser audio player + one-click MP3 download
- Collapsible view of the generated script
- API keys entered safely in the sidebar (kept only for the session)

---

## 📋 Requirements

- **Python 3.8+**
- Three API keys:
  - **OpenAI** → https://platform.openai.com (API Keys)
  - **ElevenLabs** → https://elevenlabs.io (Profile → API Key — must have the **Text to Speech** permission)
  - **Firecrawl** → https://firecrawl.dev (Dashboard)

> Note: OpenAI and ElevenLabs usage is billed per use. Make sure your accounts
> have credits, or generation will fail with a quota/billing error.

---

## 🚀 Installation

1. Clone or download this project, then open a terminal in the project folder.

2. (Recommended) Create and activate a virtual environment:

   **Windows**
   ```bat
   python -m venv venv
   venv\Scripts\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

   > On Windows, if `pip` isn't recognized, use `py -m pip install -r requirements.txt`.
   > If you use Anaconda/Miniconda, install with the full interpreter path, e.g.
   > `"C:\Users\<you>\miniconda3\python.exe" -m pip install -r requirements.txt`.

---

## ▶️ Running the App

```bash
streamlit run blog_to_podcast.py
```

If `streamlit` isn't recognized:
```bash
python -m streamlit run blog_to_podcast.py
```

The app opens at **http://localhost:8501**.

---

## 🧭 How to Use

1. In the **sidebar**, paste your **OpenAI**, **ElevenLabs**, and **Firecrawl** API keys.
2. Pick a **narrator voice** and an **episode length** (optional).
3. In the main panel, enter the **Blog URL** you want to convert.
4. Click **🎙️ Generate Podcast**.
5. **Play** the episode in the browser, or **Download** it as an MP3.
6. Expand **📄 View podcast script** to read the generated text.

---

## ⚙️ Configuration Notes

- **Model:** the app uses `gpt-5.4-mini`. To change it, edit this line in
  `blog_to_podcast.py`:
  ```python
  model=OpenAIChat(id="gpt-5.4-mini"),
  ```
  You can swap in another OpenAI model (e.g. `gpt-5-mini`, `gpt-4o`).

- **Voices:** edit the `VOICES` dictionary in `blog_to_podcast.py` to add or
  change ElevenLabs voice IDs.

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---|---|
| `'pip' / 'streamlit' is not recognized` | Use `py -m pip ...` / `py -m streamlit ...`, or add Python to PATH. |
| `ModuleNotFoundError: No module named 'agno'` (or `openai`) | Run `pip install -r requirements.txt` into the **same** Python that runs the app. |
| ElevenLabs: *missing permission `text_to_speech`* | Recreate the ElevenLabs key with **Text to Speech** enabled. |
| OpenAI: `API key not valid` / quota error | Check the key is correct and the account has credits. |
| `UserWarning: Field name "json" ... shadows an attribute` | Harmless warning from Firecrawl — safe to ignore. |
| Changes don't show up | Replace the file in the folder Streamlit runs from, restart, then hard-refresh (`Ctrl + Shift + R`). |

---

## 📁 Project Structure

```
.
├── blog_to_podcast.py    # The Streamlit app
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

---

## 📜 License

Use freely for your own projects. API usage is subject to the terms of OpenAI,
ElevenLabs, and Firecrawl.
