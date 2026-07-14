import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("API KEY")

client = genai.Client(api_key=api_key)

st.set_page_config(
    page_title="🧠 The Memory Vault",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>

.main{
    background:#f5f7fb;
}

.block-container{
    padding-top:2rem;
}

header{
    visibility:hidden;
}

.stChatInput{
    position:fixed;
    bottom:15px;
}

.title{
background:linear-gradient(90deg,#2563eb,#7c3aed);
padding:25px;
border-radius:18px;
color:white;
text-align:center;
box-shadow:0px 8px 20px rgba(0,0,0,.15);
margin-bottom:20px;
}

.sidebar-title{
font-size:22px;
font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="title">
<h1>🤖 The Memory Vault</h1>
<p>An AI Chatbot powered by Gemini with Persistent Memory</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.title("⚙️ AI Configuration")

personality = st.sidebar.selectbox(
    "Choose Personality",
    [
        "Helpful Assistant",
        "Teacher",
        "Programmer",
        "Motivational Coach",
        "Comedian",
        "Story Teller"
    ]
)

intensity = st.sidebar.slider(
    "Response Creativity",
    min_value=0.0,
    max_value=2.0,
    value=1.0,
    step=0.1
)

st.sidebar.markdown("---")

if st.sidebar.button("🗑 Clear Chat"):

    st.session_state.messages = []

    st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("💬 Ask me anything..."):

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    try:

        system_prompt = f"""
        You are a {personality}.
        Respond with a creativity level of {intensity}.
        Keep your responses friendly, helpful and engaging.
        """

        conversation = [
            {
                "role": "user" if msg["role"] == "user" else "model",
                "parts": [{"text": msg["content"]}]
            }
            for msg in st.session_state.messages
        ]

        conversation.insert(
            0,
            {
                "role": "user",
                "parts": [{"text": system_prompt}]
            }
        )

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=conversation
        )

        ai_reply = response.text

    except Exception as e:

        ai_reply = f"❌ Error: {e}"

    with st.chat_message("assistant"):

        message_placeholder = st.empty()

        displayed_text = ""

        for word in ai_reply.split():

            displayed_text += word + " "

            message_placeholder.markdown(displayed_text + "▌")

        message_placeholder.markdown(displayed_text)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": ai_reply
        }
    )

st.markdown("---")

st.caption(
    "🤖 Powered by Google Gemini • Built with Streamlit • MirAI School of Technology"
)