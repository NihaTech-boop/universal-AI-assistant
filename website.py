
import streamlit as st
from google import genai
from google.genai import types

# -----------------------------------
# PAGE SETTINGS
# -----------------------------------
st.set_page_config(
    page_title="Universal AI Assistant",
    page_icon="🤖",
    layout="wide"
)

MODEL_NAME = "gemini-3.8-flash"

# -----------------------------------
# GEMINI API CONNECTION
# -----------------------------------
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=API_KEY)
except Exception:
    client = None

# -----------------------------------
# BEAUTIFUL DARK THEME
# -----------------------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #050711, #10172b, #080b18);
    color: #ffffff !important;
}

[data-testid="stAppViewContainer"],
[data-testid="stHeader"],
[data-testid="stSidebar"] {
    background-color: #080d1b !important;
}

html, body, p, label, span, li,
h1, h2, h3, h4, h5, h6,
.stMarkdown, .stMarkdown p {
    color: #ffffff !important;
}

[data-testid="stWidgetLabel"] p {
    color: #ffffff !important;
}

.stTextArea textarea,
.stTextInput input,
.stChatInput textarea {
    background-color: #171f35 !important;
    color: #ffffff !important;
    border: 1px solid #6475a5 !important;
    border-radius: 12px !important;
    -webkit-text-fill-color: #ffffff !important;
}

.stTextArea textarea::placeholder,
.stTextInput input::placeholder {
    color: #c5cce0 !important;
}

.stButton > button {
    background: linear-gradient(90deg, #6558e8, #168bd5) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: bold !important;
    padding: 10px 18px !important;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #887aff, #27b4ef) !important;
    color: #ffffff !important;
    border: 1px solid #ffffff !important;
}

button[data-baseweb="tab"] {
    color: #ffffff !important;
    background-color: #141c31 !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #ffffff !important;
    background-color: #5546bb !important;
}

[data-testid="stChatMessage"] {
    background-color: #151e34 !important;
    border: 1px solid #354467 !important;
    border-radius: 15px !important;
}

[data-testid="stChatMessage"] p {
    color: #ffffff !important;
}

.hero-card {
    background: linear-gradient(120deg, #24205b, #123c63, #17213e);
    padding: 30px 20px;
    border-radius: 20px;
    border: 1px solid #6475c9;
    text-align: center;
    margin-bottom: 20px;
}

.hero-card h1 {
    color: #ffffff !important;
    font-size: 34px;
}

.hero-card p {
    color: #ffffff !important;
    font-size: 16px;
}

.feature-card {
    background: #151e34;
    border: 1px solid #39496e;
    border-radius: 15px;
    padding: 18px;
    margin-bottom: 12px;
}

.feature-card h3 {
    color: #ffffff !important;
}

.feature-card p {
    color: #e4e9ff !important;
}

hr {
    border-color: #465579 !important;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# AI RESPONSE FUNCTION
# -----------------------------------
def ask_ai(prompt, instruction, max_tokens=1500):
    if client is None:
        return "Gemini API key not found. Please check Streamlit Secrets."

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=instruction,
                temperature=0.6,
                max_output_tokens=max_tokens
            )
        )

        if response.text:
            return response.text.strip()

        return "I could not generate a response. Please try again."

    except Exception as e:
        return f"Sorry, something went wrong: {str(e)}"


# -----------------------------------
# HEADER
# -----------------------------------
st.markdown("""
<div class="hero-card">
    <h1>🤖 Universal AI Assistant</h1>
    <p>Your Smart AI Companion for Learning, Creativity and Everyday Life</p>
    <p>✨ Ask Anything • Learn Anything • Create Anything ✨</p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    "Welcome! Ask questions in your preferred language and explore all the AI tools."
)

# -----------------------------------
# FEATURE TABS
# -----------------------------------
tabs = st.tabs([
    "💬 AI Chatbot",
    "📝 Notes Summarizer",
    "⭐ Important Points",
    "🔑 Important Keywords",
    "📚 Study Tips",
    "💡 Motivation"
])

# -----------------------------------
# TAB 1: UNIVERSAL AI CHATBOT
# -----------------------------------
with tabs[0]:

    st.subheader("💬 Talk to Your AI Assistant")

    st.write(
        "Ask questions about education, science, technology, "
        "coding, business, career, creativity, or everyday life."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if st.button("🗑️ Clear Chat", key="clear_chat"):
        st.session_state.messages = []
        st.rerun()

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input("Ask me anything...")

    if user_question:
        st.session_state.messages.append({
            "role": "user",
            "content": user_question
        })

        with st.chat_message("user"):
            st.markdown(user_question)

        history = st.session_state.messages[-12:]

        conversation = "\n".join(
            [
                ("User: " if item["role"] == "user" else "Assistant: ")
                + item["content"]
                for item in history
            ]
        )

        instruction = """
        You are Universal AI Assistant, a friendly and intelligent
        general-purpose AI assistant.

        Answer questions on a wide range of topics including education,
        science, technology, mathematics, programming, business,
        careers, creativity and everyday life.

        Reply in the same language the user uses.
        Support Telugu, English and other languages.

        Explain difficult topics in simple words.
        Give step-by-step solutions for mathematics.
        Use examples when useful.
        Be friendly, clear, accurate and helpful.
        Do not give generic placeholder answers.
        """

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = ask_ai(
                    conversation,
                    instruction,
                    max_tokens=2000
                )
                st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


# -----------------------------------
# TAB 2: NOTES SUMMARIZER
# -----------------------------------
with tabs[1]:

    st.subheader("📝 Notes Summarizer")

    notes = st.text_area(
        "Paste your notes here:",
        height=220,
        placeholder="Enter your study notes..."
    )

    if st.button("✨ Summarize Notes", key="summarize"):
        if notes.strip():

            with st.spinner("Summarizing your notes..."):
                result = ask_ai(
                    notes,
                    """
                    Summarize these notes in clear and simple language.
                    Include the main ideas, important facts and headings.
                    Preserve important information.
                    Reply in the same language as the notes.
                    """
                )

            st.markdown("### 📋 Summary")
            st.markdown(result)

        else:
            st.warning("Please enter your notes first.")


# -----------------------------------
# TAB 3: IMPORTANT POINTS
# -----------------------------------
with tabs[2]:

    st.subheader("⭐ Important Points")

    chapter = st.text_area(
        "Paste your chapter or topic:",
        height=220,
        placeholder="Enter your chapter content..."
    )

    if st.button("⭐ Find Important Points", key="points"):
        if chapter.strip():

            with st.spinner("Finding important points..."):
                result = ask_ai(
                    chapter,
                    """
                    Extract the most important points from this content.
                    Present them as numbered bullet points.
                    Keep them useful for exam preparation.
                    Use simple language and reply in the same language.
                    """
                )

            st.markdown("### 🎯 Important Points")
            st.markdown(result)

        else:
            st.warning("Please enter some content first.")


# -----------------------------------
# TAB 4: IMPORTANT KEYWORDS
# -----------------------------------
with tabs[3]:

    st.subheader("🔑 Important Keywords")

    keyword_text = st.text_area(
        "Enter your topic or notes:",
        height=220,
        placeholder="Paste your notes or topic here..."
    )

    if st.button("🔍 Find Keywords", key="keywords"):
        if keyword_text.strip():

            with st.spinner("Finding keywords..."):
                result = ask_ai(
                    keyword_text,
                    """
                    Identify important keywords and their meanings.
                    Present them in an easy-to-read list.
                    Explain difficult terms simply.
                    Reply in the same language as the input.
                    """
                )

            st.markdown("### 🔑 Important Keywords")
            st.markdown(result)

        else:
            st.warning("Please enter some content first.")


# -----------------------------------
# TAB 5: STUDY TIPS
# -----------------------------------
with tabs[4]:

    st.subheader("📚 Personalized Study Tips")

    subject = st.text_input(
        "Enter your subject:",
        placeholder="Example: Mathematics, Science, English"
    )

    study_goal = st.text_area(
        "What do you want to achieve?",
        placeholder="Example: Prepare for exams, improve understanding..."
    )

    if st.button("📖 Get Study Tips", key="study_tips"):
        if subject.strip():

            prompt = (
                f"Subject: {subject}\n"
                f"Study goal: {study_goal}"
            )

            with st.spinner("Preparing your study plan..."):
                result = ask_ai(
                    prompt,
                    """
                    Act as a helpful study mentor.
                    Give practical study tips, a simple study plan,
                    revision techniques and useful suggestions.
                    Keep the advice encouraging and easy to follow.
                    Reply in the same language as the user.
                    """
                )

            st.markdown("### 📚 Your Study Plan")
            st.markdown(result)

        else:
            st.warning("Please enter a subject first.")


# -----------------------------------
# TAB 6: MOTIVATION
# -----------------------------------
with tabs[5]:

    st.subheader("💡 Daily Motivation")

    name = st.text_input(
        "Your name (optional):",
        placeholder="Enter your name"
    )

    goal = st.text_area(
        "What is your dream or goal?",
        placeholder="Tell us what you want to achieve..."
    )

    if st.button("💖 Motivate Me", key="motivation"):
        prompt = (
            f"Name: {name}\n"
            f"Dream or goal: {goal}"
        )

        with st.spinner("Creating your motivation..."):
            result = ask_ai(
                prompt,
                """
                You are a positive and inspiring motivational mentor.
                Give a meaningful, personalized motivational message.
                Include practical encouragement and one small action
                the person can take today.
                Reply in the same language as the user.
                """
            )

        st.markdown("### 🌟 Your Motivation")
        st.markdown(result)


# -----------------------------------
# FOOTER
# -----------------------------------
st.markdown("---")

st.markdown("""
<div style="text-align:center; padding:15px;">
    <h3 style="color:white;">🤖 Universal AI Assistant</h3>
    <p style="color:#dce5ff;">
        Learn • Explore • Create • Grow
    </p>
    <p style="color:#aebce0;">
        Powered by Google Gemini AI
    </p>
</div>
""", unsafe_allow_html=True)
