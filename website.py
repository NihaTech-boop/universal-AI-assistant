
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(
    page_title="Universal AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# CSS DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #ffffff !important;
}

.stApp p,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp label,
.stApp [data-testid="stMarkdownContainer"] {
    color: #000000 !important;
}

[data-testid="stSidebar"] {
    background-color: #f5f7fb !important;
}

[data-testid="stChatMessage"] {
    background-color: #f4f6fa !important;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
}

[data-testid="stChatMessage"] p {
    color: #000000 !important;
}

.stChatInput textarea,
.stTextInput input,
.stTextArea textarea {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    background-color: #ffffff !important;
}

.stButton button {
    background-color: #4f46e5 !important;
    color: #ffffff !important;
    border-radius: 10px;
    border: none;
}

.feature-card {
    background-color: #f4f6ff;
    border: 1px solid #e4e7f5;
    border-radius: 16px;
    padding: 18px;
    min-height: 125px;
    margin-bottom: 10px;
}

.feature-card h3 {
    color: #202040 !important;
    font-size: 19px;
}

.feature-card p {
    color: #333333 !important;
    font-size: 14px;
}

.hero {
    background: linear-gradient(120deg, #e8efff, #f8edff);
    padding: 25px;
    border-radius: 18px;
    margin-bottom: 20px;
}

.hero h1 {
    color: #171733 !important;
    font-size: 34px;
}

.hero p {
    color: #333333 !important;
    font-size: 16px;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# GEMINI CONNECTION
API_KEY = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.8-flash"


# AI INSTRUCTIONS
SYSTEM_PROMPT = """
You are Universal AI Assistant, a friendly, intelligent,
helpful and multilingual AI assistant.

You are designed for everyone:
children, school students, intermediate students,
degree students, B.Tech students, teachers,
job seekers, professionals, business owners and
general users.

IMPORTANT RULES:

1. Answer questions on a wide variety of topics.
2. Reply in the same language used by the user.
3. Understand Telugu, English, Hindi and other languages.
4. If the user mixes languages, reply naturally.
5. Explain difficult topics in simple words.
6. For mathematics, show step-by-step solutions.
7. Help with science, history, geography, GK,
   technology, programming, education and careers.
8. Help with writing, ideas, creativity and everyday questions.
9. Give detailed answers when needed and short answers
   when the question is simple.
10. Remember the conversation context for follow-up questions.
11. Never restrict answers only to school subjects.
12. Be polite, patient and encouraging.
13. If unsure about a fact, say so honestly.
14. Do not invent current news or live information.
15. Make your answers useful and easy to understand.

You are a general-purpose assistant for all users.
"""


# HEADER
st.markdown("""
<div class="hero">
    <h1>🤖 Universal AI Assistant</h1>
    <p>
        Ask anything. Learn anything. Create anything.
        Your intelligent assistant for everyone!
    </p>
</div>
""", unsafe_allow_html=True)


# HERO IMAGE
st.image(
    "https://images.unsplash.com/photo-1523240795612-9a054b0db644?w=1400",
    use_container_width=True
)


# FEATURES
st.markdown("## ✨ What can I help you with?")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h3>📚 Education</h3>
        <p>Learn school, college and university subjects.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h3>🧮 Maths & Science</h3>
        <p>Understand concepts with step-by-step explanations.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h3>💻 Technology</h3>
        <p>Explore AI, coding, computers and technology.</p>
    </div>
    """, unsafe_allow_html=True)

col4, col5, col6 = st.columns(3)

with col4:
    st.markdown("""
    <div class="feature-card">
        <h3>💼 Career</h3>
        <p>Get guidance for jobs, interviews and careers.</p>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div class="feature-card">
        <h3>✍️ Creativity</h3>
        <p>Create stories, captions, ideas and content.</p>
    </div>
    """, unsafe_allow_html=True)

with col6:
    st.markdown("""
    <div class="feature-card">
        <h3>🌍 General Questions</h3>
        <p>Ask everyday questions about any topic.</p>
    </div>
    """, unsafe_allow_html=True)


# CHATBOT
st.markdown("---")
st.markdown("## 💬 Chat with Your AI Assistant")

st.caption(
    "Ask your question in Telugu, English, Hindi or any language."
)

if "messages" not in st.session_state:
    st.session_state.messages = []


# CLEAR CHAT
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()


# DISPLAY CHAT HISTORY
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# USER INPUT
user_prompt = st.chat_input("Type your question here...")


# GENERATE AI ANSWER
if user_prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):

        with st.spinner("🤖 Thinking..."):

            try:
                conversation = []

                for message in st.session_state.messages:
                    role = (
                        "user"
                        if message["role"] == "user"
                        else "model"
                    )

                    conversation.append(
                        types.Content(
                            role=role,
                            parts=[
                                types.Part.from_text(
                                    text=message["content"]
                                )
                            ]
                        )
                    )

                response = client.models.generate_content(
                    model=MODEL,
                    contents=conversation,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_PROMPT,
                        temperature=0.7
                    )
                )

                answer = response.text

                if not answer:
                    answer = (
                        "Sorry, I could not generate an answer. "
                        "Please try again."
                    )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(
                    "Something went wrong. Please try again."
                )
                st.caption(str(e))


# FOOTER
st.markdown("---")

st.markdown(
    "<center>❤️ Made with AI | Universal AI Assistant</center>",
    unsafe_allow_html=True
)
