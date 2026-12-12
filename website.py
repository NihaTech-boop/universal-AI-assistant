
import streamlit as st
from google import genai
from google.genai import types

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="Universal AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------- DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background-color: #f7f9ff;
}
h1, h2, h3, p, label, .stMarkdown {
    color: #172554 !important;
}
.stButton button {
    border-radius: 10px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ---------------- API CONNECTION ----------------
try:
    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )
except Exception:
    st.error("Gemini API key is missing. Please check Streamlit Secrets.")
    st.stop()

MODEL = "gemini-3.8-flash"

# ---------------- AI FUNCTION ----------------
def ask_ai(prompt, instruction):
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=instruction,
            temperature=0.7
        )
    )
    return response.text

# ---------------- HEADER ----------------
st.title("🤖 Universal AI Assistant")
st.write("Your smart learning and everyday AI companion.")
st.divider()

st.info(
    "For Students • Teachers • Professionals • Job Seekers • Everyone"
)

# ---------------- TABS ----------------
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "💬 AI Chatbot",
    "📝 Notes Summarizer",
    "⭐ Important Points",
    "🔑 Keywords",
    "📚 Study Tips",
    "🌟 Motivation"
])

# ---------------- 1. CHATBOT ----------------
with tab1:
    st.header("💬 Ask Anything")

    st.write("Ask questions in your preferred language.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Type your question here...")

    if question:
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    history = "\n".join([
                        f'{m["role"]}: {m["content"]}'
                        for m in st.session_state.messages[-10:]
                    ])

                    answer = ask_ai(
                        history,
                        "You are a helpful universal AI assistant. "
                        "Answer questions on any topic clearly and accurately. "
                        "Reply in the same language used by the user. "
                        "Explain difficult topics in simple words. "
                        "Give step-by-step solutions for mathematics. "
                        "Be helpful to students, teachers and people of all ages."
                    )

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Something went wrong: {e}")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ---------------- 2. NOTES SUMMARIZER ----------------
with tab2:
    st.header("📝 Notes Summarizer")
    st.write("Convert long notes into short and easy summaries.")

    notes = st.text_area(
        "Paste your notes here:",
        height=200,
        key="summary_notes"
    )

    if st.button("Summarize Notes"):
        if notes.strip():
            with st.spinner("Summarizing your notes..."):
                try:
                    result = ask_ai(
                        notes,
                        "Summarize these notes in simple language. "
                        "Use clear headings and bullet points. "
                        "Keep all important information. "
                        "Reply in the same language as the notes."
                    )
                    st.subheader("Your Summary")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please enter your notes first.")

# ---------------- 3. IMPORTANT POINTS ----------------
with tab3:
    st.header("⭐ Important Points Finder")
    st.write("Find the most important points from your text.")

    text_input = st.text_area(
        "Enter your lesson or topic:",
        height=200,
        key="important_text"
    )

    if st.button("Find Important Points"):
        if text_input.strip():
            with st.spinner("Finding important points..."):
                try:
                    result = ask_ai(
                        text_input,
                        "Extract the most important points from this text. "
                        "Present them as numbered points with short explanations. "
                        "Do not miss key facts. Use the same language as the input."
                    )
                    st.subheader("Important Points")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please enter some text.")

# ---------------- 4. KEYWORDS ----------------
with tab4:
    st.header("🔑 Important Keywords")
    st.write("Discover important words and their meanings.")

    keyword_text = st.text_area(
        "Enter your topic or notes:",
        height=200,
        key="keyword_text"
    )

    if st.button("Find Keywords"):
        if keyword_text.strip():
            with st.spinner("Finding keywords..."):
                try:
                    result = ask_ai(
                        keyword_text,
                        "Find the important keywords in this text. "
                        "Give a simple meaning and a short explanation "
                        "for each keyword. Use the same language as the input."
                    )
                    st.subheader("Important Keywords")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please enter some text.")

# ---------------- 5. STUDY TIPS ----------------
with tab5:
    st.header("📚 Smart Study Tips")
    st.write("Get helpful study guidance for your learning goals.")

    study_topic = st.text_input(
        "What do you want study tips for?"
    )

    if st.button("Get Study Tips"):
        if study_topic.strip():
            with st.spinner("Preparing your study tips..."):
                try:
                    result = ask_ai(
                        study_topic,
                        "Give practical, easy-to-follow study tips. "
                        "Use a numbered list and simple language. "
                        "Reply in the same language as the user's question."
                    )
                    st.subheader("Your Study Tips")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please enter a subject or goal.")

# ---------------- 6. MOTIVATION ----------------
with tab6:
    st.header("🌟 Daily Motivation")
    st.write("A little motivation can make a big difference!")

    motivation_topic = st.text_input(
        "What do you need motivation for?",
        key="motivation_topic"
    )

    if st.button("Inspire Me"):
        with st.spinner("Finding the right words..."):
            try:
                topic = motivation_topic.strip() or "daily life and personal growth"

                result = ask_ai(
                    topic,
                    "Write a meaningful and positive motivational message. "
                    "Make it encouraging, practical and original. "
                    "Reply in the same language as the user's input."
                )
                st.subheader("A Message for You")
                st.markdown(result)
            except Exception as e:
                st.error(f"Error: {e}")

# ---------------- FOOTER ----------------
st.divider()
st.markdown(
    "<center>🤖 Universal AI Assistant | Learn • Explore • Grow</center>",
    unsafe_allow_html=True
)
