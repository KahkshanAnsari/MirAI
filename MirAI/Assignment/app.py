import streamlit as st

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Identity Echo Interface",
    page_icon="🪞",
    layout="centered"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #f8f9ff, #eef1ff);
}

.block-container {
    max-width: 800px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* Title - Navy Blue */
h1 {
    color: #0B1F3A !important;
    font-weight: 800 !important;
}

/* Subtitle - Navy Blue */
.stMarkdown p {
    color: #0B1F3A;
}

/* Section */
.section {
    background: white;
    padding: 1.5rem;
    border-radius: 18px;
    border: 1px solid #e4e7f2;
    box-shadow: 0 8px 25px rgba(35, 42, 80, 0.08);
    margin-bottom: 1.5rem;
}

.section-title {
    font-size: 1.2rem;
    font-weight: 700;
    color: #24283b;
}

.section-text {
    color: #777d95;
    font-size: 0.9rem;
}

/* Button */
.stButton > button {
    width: 100%;
    height: 3.1rem;
    border-radius: 12px;
    border: none;
    background: linear-gradient(90deg, #5b5ce2, #7c5cff);
    color: white;
    font-weight: 700;
    font-size: 1rem;
}

/* Footer */
.footer {
    text-align: center;
    color: #8a8fa5;
    font-size: 0.8rem;
    margin-top: 2rem;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# TASK 1: UI SHELL
# =========================================================

st.title("🪞 Identity Echo Interface")

st.write(
    "Enter your name and message, then click Transmit "
    "to send your message."
)


# =========================================================
# TRANSMISSION CONSOLE
# =========================================================

st.markdown(
    '<div class="section">'
    '<div class="section-title">📡 Transmission Console</div>'
    '<div class="section-text">'
    'Provide your details below and transmit your message.'
    '</div>'
    '</div>',
    unsafe_allow_html=True
)


# =========================================================
# TASK 2: MULTI-DATA COLLECTION
# =========================================================

user_name = st.text_input(
    "Name",
    placeholder="Enter your name..."
)

user_message = st.text_input(
    "Message",
    placeholder="Type your message..."
)


# =========================================================
# TASK 3: ACTION GATE
# =========================================================

if st.button("🚀 Transmit"):

    # =====================================================
    # TASK 4: CONDITIONAL ROUTING
    # =====================================================

    if not user_name:
        st.error("Please provide your name.")

    elif not user_message:
        st.warning("Please type a message to transmit.")

    # =====================================================
    # TASK 5: FORMATTED OUTPUT
    # =====================================================

    else:

        st.success(
            f"Transmission successful! Greetings, {user_name}. "
            f"We received your message: {user_message}"
        )

        # =================================================
        # ADVANCED CHALLENGE
        # =================================================

        character_count = len(user_message)

        token_count = character_count / 4

        st.info(
            f"System Check: Your message will consume approximately "
            f"{token_count:.2f} tokens from our context window."
        )

        # =================================================
        # METRICS
        # =================================================

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Character Count",
                character_count
            )

        with col2:
            st.metric(
                "Estimated Tokens",
                f"{token_count:.2f}"
            )


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    '<div class="footer">'
    'Identity Echo Interface<br>'
    'MirAI School of Technology · AI Builder Track · Assignment 1'
    '</div>',
    unsafe_allow_html=True
)