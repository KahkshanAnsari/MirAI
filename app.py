import streamlit as st

st.set_page_config(
    page_title="The Identity Echo Interface",
    page_icon="🛰️",
    layout="centered"
)

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.stButton>button {
    width: 100%;
    background-color: #4F46E5;
    color: white;
    border-radius: 10px;
    height: 3em;
    font-size: 18px;
    font-weight: bold;
}
.stButton>button:hover {
    background-color: #4338CA;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("🛰️ The Identity Echo Interface")
st.write(
    "Welcome! Enter your details below and click **Transmit** to send your message."
)

st.divider()

with st.container():
    st.subheader("📋 User Details")

    user_name = st.text_input(
        "👤 Name",
        placeholder="Enter your name"
    )

    user_message = st.text_area(
        "💬 Message",
        placeholder="Type your message here...",
        height=150
    )

if st.button("🚀 Transmit"):

    if user_name.strip() == "":
        st.error("❌ Please provide your name.")

    elif user_message.strip() == "":
        st.warning("⚠️ Please type a message to transmit.")

    else:
        st.success(
            f"✅ Transmission successful! Greetings, **{user_name}**.\n\n"
            f"We received your message:\n\n"
            f"> {user_message}"
        )

        total_characters = len(user_message)
        token_count = total_characters / 4

        st.info(
            f"ℹ️ System Check:\n\n"
            f"• Total Characters: **{total_characters}**\n"
            f"• Estimated Tokens: **{token_count:.2f}**"
        )

        st.balloons()

st.divider()

st.caption("Developed using Streamlit")