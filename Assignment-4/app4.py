import streamlit as st
import requests
import urllib.parse
import random

st.set_page_config(
    page_title="🎨 AI Image Studio",
    page_icon="🖼️",
    layout="wide"
)

st.title("🎨 AI Image Studio")
st.write("Generate stunning AI images using Pollinations AI.")

# ---------------- Sidebar ---------------- #

st.sidebar.header("⚙️ Image Settings")

art_style = st.sidebar.selectbox(
    "Art Style",
    [
        "Realistic",
        "Anime",
        "Cyberpunk",
        "Fantasy",
        "Watercolor",
        "Pixel Art",
        "Oil Painting"
    ]
)

width = st.sidebar.slider(
    "Width",
    min_value=256,
    max_value=1024,
    value=512,
    step=64
)

height = st.sidebar.slider(
    "Height",
    min_value=256,
    max_value=1024,
    value=512,
    step=64
)

magic = st.sidebar.checkbox("✨ Enable Magic Enhance")

# ---------------- Prompt ---------------- #

prompt = st.text_input(
    "Enter your prompt",
    placeholder="A dragon flying over snowy mountains..."
)

generate = st.button("🎨 Generate Image")
surprise = st.button("🎲 Surprise Me!")

surprise_prompts = [
    "An astronaut riding a horse on Mars",
    "A cyberpunk street food vendor in Tokyo",
    "A floating castle above the clouds",
    "A giant whale swimming through the sky",
    "A cat wearing futuristic armor fighting robots"
]

# ---------------- Function ---------------- #

def generate_image(user_prompt):

    full_prompt = f"{user_prompt}, {art_style} style"

    if magic:
        full_prompt += ", masterpiece, 8k resolution, highly detailed, trending on artstation, unreal engine 5 render"

    encoded_prompt = urllib.parse.quote(full_prompt)

    url = (
        f"https://image.pollinations.ai/prompt/{encoded_prompt}"
        f"?width={width}&height={height}"
    )

    st.image(
        url,
        caption="Generated Image",
        use_container_width=True
    )

    image = requests.get(url)

    if image.status_code == 200:

        st.download_button(
            "⬇️ Download Image",
            image.content,
            file_name=f"{art_style.lower()}_image.png",
            mime="image/png"
        )

# ---------------- Logic ---------------- #

if generate:

    if prompt.strip() == "":
        st.warning("Please enter a prompt.")

    else:
        generate_image(prompt)

if surprise:

    random_prompt = random.choice(surprise_prompts)

    st.success(f"Prompt: {random_prompt}")

    generate_image(random_prompt)