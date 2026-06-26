import pathlib
import streamlit as st
import os
import base64

from dotenv import load_dotenv
from google import genai

from PIL import Image

st.markdown("<div style='height:80px;'></div>", unsafe_allow_html=True)

logo = Image.open("assets/logo.png")

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.image(logo, width=500)
    
    

def get_base64(file_path):
    with open(file_path, "rb") as image:
        return base64.b64encode(image.read()).decode()

def load_css(file_path):
    with open(file_path) as f:
        st.html(f"<style>{f.read()}</style>")

bg_image = get_base64("assets/background.jpg")

st.markdown(f"""
<style>

.stApp {{
    background-image: url("data:image/jpg;base64,{bg_image}");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}}

</style>
""", unsafe_allow_html=True)

css_path = pathlib.Path("assets/style.css")
load_css(css_path)

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

st.set_page_config(
    page_title="FΛПƬΛƧIFY",
    page_icon="✒️",
    layout="centered"
)


# Genre selection box
genre = st.selectbox(
    "Choose a Genre",
    [
        "Fantasy",
        "Sci-Fi",
        "Mystery",
        "Horror",
        "Adventure",
        "Comedy"
    ]
)

# Main Character name input
character = st.text_input(
    "Main Character",
    placeholder="Example: A lonely wizard"
)

# Story Setting
setting = st.text_input(
    "Story Setting",
    placeholder="Example: An ancient kingdom"
)

# Story Length
length = st.select_slider(
    "Story Length",
    options=["Short", "Medium", "Long"]
)

# Writing Style
style = st.selectbox(
    "Writing Style",
    [
        "Funny",
        "Serious",
        "Dark",
        "Emotional",
        "Epic"
    ]
)

# Story ending Style
ending_style = st.selectbox(
    "Story Ending Style",
    [
        "Happy",
        "Bad",
        "Plot Twist",
        "Satisfying",
        "Thoughtful"
    ]
)


# Generate Button
left, right = st.columns([3, 2])

with right:
    generate = st.button(
        "Fσɾɠҽ ყσυɾ ʂƚσɾყ",
        key="pulse",
        use_container_width=True
    )

if generate:

    if character == "":
        st.error("⚠️ Please enter a main character.")

    elif setting == "":
        st.error("⚠️ Please enter a story setting.")

    else:

        prompt = f"""
        Write a {length.lower()} {style.lower()} {genre.lower()} story.

        Main Character:
        {character}

        Setting:
        {setting}

        Ending Style:
        {ending_style}

        Make the story engaging.
        """

        try:
            with st.spinner("Generating your story..."):

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt,
                )

            st.success("Story generated successfully! 🎉")
            st.subheader("📖 Your Story")
            st.write(response.text)

        except Exception as e:
            st.error("Something went wrong.")
            st.exception(e)



st.write("Made By [@Abinash](https://https://www.linkedin.com/in/abinash-swain-214894314/)")
