"""
📰 ➡️ 🎙️  Blog to Podcast Agent
--------------------------------------------------------------------
Convert any blog post into a listenable podcast episode.

Pipeline:
    Firecrawl     -> scrapes the blog content from a URL
    GPT-5.4 mini  -> summarizes it into a conversational podcast script
    ElevenLabs    -> turns the script into natural-sounding audio

Run with:
    streamlit run blog_to_podcast.py
"""

import os
from uuid import uuid4

import streamlit as st
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.firecrawl import FirecrawlTools
from elevenlabs import ElevenLabs

# --------------------------------------------------------------------------- #
# Page configuration
# --------------------------------------------------------------------------- #
st.set_page_config(
    page_title="Blog to Podcast",
    page_icon="🎙️",
    layout="centered",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------------------------------- #
# Styling  (fresh teal / cyan theme with an amber accent)
# --------------------------------------------------------------------------- #
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;500;600;700;800&display=swap');
    html, body, [class*="css"] { font-family: 'Sora', sans-serif; }

    /* New color scheme: deep teal-navy with cyan/emerald glows */
    .stApp {
        background:
            radial-gradient(900px 520px at 8% -10%, rgba(34,211,238,0.18), transparent 60%),
            radial-gradient(820px 520px at 100% 0%, rgba(16,185,129,0.16), transparent 55%),
            radial-gradient(760px 620px at 50% 125%, rgba(251,191,36,0.12), transparent 60%),
            linear-gradient(160deg, #061018 0%, #0a1a26 50%, #07141f 100%);
        color: #E6F2F4;
    }

    #MainMenu, footer { visibility: hidden; }
    header[data-testid="stHeader"] { background: transparent; }
    [data-testid="stSidebarCollapsedControl"] { visibility: visible !important; display: flex !important; }
    .block-container { padding-top: 2.4rem; max-width: 780px; }

    /* Hero */
    .hero { text-align: center; margin-bottom: 1.8rem; }
    .badge {
        display: inline-block; font-size: 0.72rem; letter-spacing: 0.16em;
        text-transform: uppercase; color: #9fe9e0;
        background: rgba(34,211,238,0.12); border: 1px solid rgba(34,211,238,0.34);
        padding: 0.32rem 0.95rem; border-radius: 999px; margin-bottom: 0.7rem;
    }
    .hero h1 {
        font-size: 2.9rem; font-weight: 800; line-height: 1.06; margin: 0.2rem 0 0.5rem 0;
        background: linear-gradient(95deg, #22d3ee 0%, #2dd4bf 45%, #fbbf24 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    .hero p { color: #9fb4ba; font-size: 1.06rem; max-width: 520px; margin: 0 auto; }

    .field-label { font-size: 0.92rem; font-weight: 600; color: #c7e6e6; margin-bottom: 0.4rem; }

    /* Main URL bar — LIGHT background, BLACK text */
    .block-container .stTextInput > div > div > input {
        background: #f3f7f7 !important;
        color: #000000 !important;
        font-weight: 600 !important;
        border: 1px solid rgba(255,255,255,0.25) !important;
        border-radius: 12px !important;
        padding: 0.85rem 1rem !important;
        font-size: 1.0rem !important;
        caret-color: #000 !important;
    }
    .block-container .stTextInput > div > div > input::placeholder {
        color: #6a6a72 !important; font-weight: 500 !important;
    }
    .block-container .stTextInput > div > div > input:focus {
        border-color: #22d3ee !important;
        box-shadow: 0 0 0 3px rgba(34,211,238,0.28) !important;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] { background: rgba(6,18,26,0.92); border-right: 1px solid rgba(255,255,255,0.06); }
    section[data-testid="stSidebar"] .stTextInput > div > div > input {
        background: rgba(255,255,255,0.06) !important; color: #fff !important;
        border: 1px solid rgba(255,255,255,0.14) !important; border-radius: 10px !important;
    }
    section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background: rgba(255,255,255,0.06) !important; border-radius: 10px !important;
    }

    /* ===== HIGHLIGHTED Generate button — glowing amber pulse ===== */
    @keyframes pulseGlow {
        0%   { box-shadow: 0 0 0 0 rgba(251,191,36,0.55), 0 10px 30px rgba(249,115,22,0.45); }
        70%  { box-shadow: 0 0 0 16px rgba(251,191,36,0.0), 0 10px 34px rgba(249,115,22,0.55); }
        100% { box-shadow: 0 0 0 0 rgba(251,191,36,0.0), 0 10px 30px rgba(249,115,22,0.45); }
    }
    .stButton > button {
        width: 100%; border: none; border-radius: 16px; padding: 1rem 1rem;
        font-size: 1.18rem; font-weight: 800; letter-spacing: 0.02em; color: #1a1304;
        background: linear-gradient(95deg, #fde047 0%, #fbbf24 45%, #f97316 100%);
        animation: pulseGlow 2s infinite;
        transition: transform .12s ease, filter .12s ease;
    }
    .stButton > button:hover { transform: translateY(-2px) scale(1.01); filter: brightness(1.06); }
    .stButton > button:active { transform: translateY(0) scale(0.99); }
    .stButton > button:disabled {
        opacity: 0.5; background: #2a3a3f; color: #8aa; animation: none; box-shadow: none;
    }

    audio { width: 100%; border-radius: 12px; }
    .stDownloadButton > button {
        width: 100%; border-radius: 12px; font-weight: 600; color: #C9F7EF;
        background: rgba(34,211,238,0.14); border: 1px solid rgba(34,211,238,0.4);
    }
    .stDownloadButton > button:hover { background: rgba(34,211,238,0.26); }

    .footnote { text-align: center; color: #6f8a8f; font-size: 0.82rem; margin-top: 2rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------- #
# Sidebar – API keys & options
# --------------------------------------------------------------------------- #
with st.sidebar:
    st.header("🔑 API Keys")
    openai_key = st.text_input("OpenAI API Key", type="password")
    elevenlabs_key = st.text_input("ElevenLabs API Key", type="password")
    firecrawl_key = st.text_input("Firecrawl API Key", type="password")

    st.markdown("---")
    st.header("🎚️ Voice")
    VOICES = {
        "George — warm narrator": "JBFqnCBsd6RMkjVDRZzb",
        "Rachel — calm female": "21m00Tcm4TlvDq8ikWAM",
        "Adam — deep male": "pNInz6obpgDQGcFmaJgB",
        "Bella — soft female": "EXAVITQu4vr4xnSDxMaL",
        "Antoni — smooth male": "ErXwobaYiN019PkySvjV",
    }
    voice_label = st.selectbox("Narrator voice", list(VOICES.keys()))
    voice_id = VOICES[voice_label]
    max_chars = st.slider("Max script length (characters)", 500, 4000, 2000, 250)

    st.markdown("---")
    with st.expander("ℹ️ Where to get keys"):
        st.markdown(
            "- **OpenAI** → platform.openai.com → API Keys\n"
            "- **ElevenLabs** → elevenlabs.io → Profile → API Key\n"
            "- **Firecrawl** → firecrawl.dev → Dashboard"
        )

keys_ready = all([openai_key, elevenlabs_key, firecrawl_key])

# --------------------------------------------------------------------------- #
# Header (no step pills)
# --------------------------------------------------------------------------- #
st.markdown(
    """
    <div class="hero">
        <div class="badge">🎙️ AI Podcast Studio</div>
        <h1>📰 ➡️ 🎙️ Blog to Podcast</h1>
        <p>Paste a blog link and get a ready-to-listen podcast episode.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------- #
# URL input + highlighted button
# --------------------------------------------------------------------------- #
st.markdown('<div class="field-label">Enter Blog URL</div>', unsafe_allow_html=True)
url = st.text_input(
    "Blog URL",
    placeholder="https://example.com/great-article",
    label_visibility="collapsed",
)
generate = st.button("🎙️  Generate Podcast", disabled=not keys_ready)


# --------------------------------------------------------------------------- #
# Helper functions
# --------------------------------------------------------------------------- #
def summarize_blog(blog_url: str, char_limit: int) -> str:
    """Scrape + summarize the blog into a podcast-ready script using GPT-5.4 mini."""
    os.environ["OPENAI_API_KEY"] = openai_key
    os.environ["FIRECRAWL_API_KEY"] = firecrawl_key

    agent = Agent(
        name="Blog Summarizer",
        model=OpenAIChat(id="gpt-5.4-mini"),
        tools=[FirecrawlTools()],
        instructions=[
            "Use Firecrawl to scrape the full content of the provided blog URL.",
            f"Write a podcast script that is engaging, conversational, and at most "
            f"{char_limit} characters long.",
            "Open with a short hook, cover the main points clearly, and close with a "
            "brief takeaway.",
            "Write in plain spoken language — no markdown, no headings, no bullet "
            "points, no stage directions. Just the words the host would say aloud.",
        ],
        markdown=False,
    )
    response = agent.run(f"Scrape and turn this blog into a podcast script: {blog_url}")
    script = response.content if hasattr(response, "content") else str(response)
    return (script or "").strip()


def synthesize_audio(script: str, eleven_voice_id: str) -> bytes:
    """Convert the script text into MP3 audio bytes via ElevenLabs."""
    client = ElevenLabs(api_key=elevenlabs_key)
    audio_stream = client.text_to_speech.convert(
        text=script,
        voice_id=eleven_voice_id,
        model_id="eleven_multilingual_v2",
        output_format="mp3_44100_128",
    )
    return b"".join(chunk for chunk in audio_stream if chunk)


# --------------------------------------------------------------------------- #
# Generation flow
# --------------------------------------------------------------------------- #
if generate:
    if not url.strip():
        st.warning("Please enter a blog URL first.")
    elif not url.strip().startswith(("http://", "https://")):
        st.warning("That doesn't look like a valid URL — include http:// or https://")
    else:
        try:
            with st.status("Producing your episode…", expanded=True) as status:
                st.write("🔎 Reading the blog and writing a script with GPT-5.4 mini…")
                script = summarize_blog(url.strip(), max_chars)

                if not script:
                    status.update(label="Couldn't read that blog", state="error")
                    st.error(
                        "No content could be extracted. The page may be blocked, "
                        "empty, or behind a login."
                    )
                else:
                    st.write("🗣️ Generating natural narration with ElevenLabs…")
                    audio_bytes = synthesize_audio(script, voice_id)
                    status.update(label="Episode ready 🎧", state="complete")

            if script:
                st.success("🎉 Your podcast is ready — press play below.")
                st.audio(audio_bytes, format="audio/mp3")
                st.download_button(
                    "⬇️  Download Episode (MP3)",
                    data=audio_bytes,
                    file_name=f"podcast_{uuid4().hex[:8]}.mp3",
                    mime="audio/mp3",
                )
                with st.expander("📄 View podcast script"):
                    st.write(script)
                    st.caption(f"{len(script)} characters")

        except Exception as e:
            st.error(f"Something went wrong: {e}")
            st.caption(
                "Common causes: an invalid API key, an out-of-credits ElevenLabs "
                "account, or a blog that blocks scraping."
            )

# --------------------------------------------------------------------------- #
# Footer
# --------------------------------------------------------------------------- #
st.markdown(
    '<div class="footnote">Built with Streamlit · GPT-5.4 mini · Firecrawl · ElevenLabs</div>',
    unsafe_allow_html=True,
)