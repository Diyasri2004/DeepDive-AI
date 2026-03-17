import streamlit as st
from core.pipeline import Pipeline
from dotenv import load_dotenv
from services.summarizer import generate_summary
from ai.keypoints import generate_keypoints
from ai.qa_engine import ask_question
from ai.chapters import generate_chapters
from ai.highlights import generate_highlights
from core.hash_manager import get_file_hash

load_dotenv()

st.set_page_config(page_title="DeepDive AI", page_icon="🚀", layout="wide")

# ---------------- THEME SELECTOR ----------------
theme = st.sidebar.selectbox("🎨 Choose Theme", ["Dark", "Light", "Neon"])

# ---------------- THEMES ----------------
if theme == "Dark":
    bg = "linear-gradient(135deg,#0f0f1a,#1a1a2e,#16213e)"
    card = "rgba(255,255,255,0.05)"
    text = "white"

elif theme == "Light":
    bg = "linear-gradient(135deg,#f8f9ff,#eef1ff,#e0e7ff)"
    card = "rgba(255,255,255,0.7)"
    text = "#111"

else:
    bg = "linear-gradient(135deg,#0f0c29,#302b63,#24243e)"
    card = "rgba(0,255,255,0.05)"
    text = "#00ffff"

# ---------------- STYLE ----------------
st.markdown(f"""
<style>
.stApp {{background:{bg}; color:{text};}}

.title {{
text-align:center;
font-size:3.4rem;
font-weight:800;
background: linear-gradient(90deg,#7f5af0,#00d4ff,#2cb67d);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;
}}

.subtitle {{
text-align:center;
font-size:18px;
margin-bottom:10px;
}}

.card {{
background:{card};
padding:30px;
border-radius:22px;
backdrop-filter: blur(14px);
border:1px solid rgba(255,255,255,0.1);
}}

.section {{
font-size:22px;
font-weight:600;
margin-bottom:15px;
}}

.timeline {{
padding:20px;
border-radius:15px;
background:rgba(255,255,255,0.05);
}}
</style>

<div style="text-align:center;font-size:24px;font-weight:600">
🚀 Upload Anything • 🧠 Understand Everything • ❓ Ask Anything • 🎓 Learn Anything
</div>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown('<div class="title">DeepDive AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">🎯 Understand any video, audio or link instantly</div>', unsafe_allow_html=True)

col1, col2 = st.columns([2,1])

# ---------------- INPUT PANEL ----------------
with col1:

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section">📥 Input Source</div>', unsafe_allow_html=True)

    input_type = st.radio("", ["🎬 Upload Video", "🎧 Upload Audio", "🔗 Paste Link"])

    file = None

    if input_type == "🎬 Upload Video":
        file = st.file_uploader("Upload video", type=["mp4","mov","avi"])

    elif input_type == "🎧 Upload Audio":
        file = st.file_uploader("Upload audio", type=["mp3","wav","m4a"])

    else:
        st.text_input("Paste media link")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- OUTPUT OPTIONS ----------------
with col2:

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section">⚙ Choose Output</div>', unsafe_allow_html=True)

    transcript_opt = st.checkbox("📝 Transcript")
    summary = st.checkbox("📄 Summary")
    keypoints = st.checkbox("💡 Key Points")
    chapters = st.checkbox("📚 Chapters")
    highlights = st.checkbox("🔥 Highlights")
    quiz = st.checkbox("🧠 Quiz (Soon)")
    eli5 = st.checkbox("🤖 Ask Questions")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- ACTIVITY LOG ----------------
activity_log = []

# ---------------- PROCESS ----------------
if file and "transcript" not in st.session_state:

    st.divider()
    st.subheader("⚙ Processing Pipeline")

    status = st.empty()

    file_bytes = file.read()
    file_hash = get_file_hash(file_bytes)

    activity_log.append("📂 File uploaded")
    status.info(activity_log[-1])

    if "processed_files" not in st.session_state:
        st.session_state.processed_files = {}

    # -------- CACHE HIT --------
    if file_hash in st.session_state.processed_files:

        activity_log.append("⚡ File already processed")
        status.success(activity_log[-1])

        st.session_state.transcript = st.session_state.processed_files[file_hash]

    # -------- NEW FILE --------
    else:

        with open("temp_file","wb") as f:
            f.write(file_bytes)

        activity_log.append("⚙ Running AI pipeline")
        status.info(activity_log[-1])

        pipeline = Pipeline("temp_file")
        transcript = pipeline.run()

        activity_log.append("🧠 Transcript generated")
        status.info(activity_log[-1])

        st.session_state.transcript = transcript
        st.session_state.processed_files[file_hash] = transcript

        st.session_state.results = {}

        activity_log.append("📦 Results cached")
        status.success("✅ Processing Complete!")

# ---------------- LOAD TRANSCRIPT ----------------
transcript = st.session_state.get("transcript", None)
cache = st.session_state.get("results", {})

# ---------------- WARNING ----------------
if transcript is None and (transcript_opt or summary or keypoints or chapters or highlights or quiz or eli5):

    st.warning("⚠ Please upload a file first.")

# ---------------- OUTPUTS ----------------
elif transcript:

    if transcript_opt:
        st.subheader("📝 Transcript")

        for seg in transcript:
            st.write(f"**{seg['timestamp']} sec** — {seg['text']}")

    if summary:

        if "summary" not in cache:
            with st.spinner("Generating summary..."):
                cache["summary"] = generate_summary(transcript)

        st.subheader("📄 Summary")
        st.write(cache["summary"])

    if keypoints:

        if "keypoints" not in cache:
            with st.spinner("Extracting insights..."):
                cache["keypoints"] = generate_keypoints(transcript)

        st.subheader("💡 Key Insights")
        st.write(cache["keypoints"])

    if chapters:

        if "chapters" not in cache:
            with st.spinner("Detecting chapters..."):
                cache["chapters"] = generate_chapters(transcript)

        st.subheader("📚 Chapters")
        st.write(cache["chapters"])

    if highlights:

        if "highlights" not in cache:
            with st.spinner("Finding key moments..."):
                cache["highlights"] = generate_highlights(transcript)

        st.subheader("🔥 Highlights")
        st.write(cache["highlights"])

    if eli5:

        st.subheader("🤖 Ask About This Content")

        question = st.text_input("Type your question")

        if question:
            with st.spinner("Thinking..."):
                st.write(ask_question(transcript, question))

    if quiz:
        st.info("🧠 Quiz generator coming soon.")

# ---------------- ACTIVITY TIMELINE ----------------
if transcript:

    st.divider()
    st.subheader("📊 Activity Timeline")

    timeline = [
        "📂 File uploaded",
        "⚙ Pipeline executed",
        "🧠 Transcript generated",
        "📦 Results cached",
        "✅ Ready"
    ]

    for step in timeline:
        st.success(step)