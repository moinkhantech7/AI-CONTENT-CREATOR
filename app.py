import streamlit as st
from google import genai
import os

# Configure Gemini API
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except (KeyError, FileNotFoundError):
        api_key = None

if not api_key:
    st.error("Please configure your Gemini API key.")
    st.stop()

client = genai.Client(api_key=api_key)

# Load Gemini model
model = "gemini-3.5-flash-lite"

# Application title
st.title("✍️ AI Content Generator")

# Enter topic
topic = st.text_input("Enter Topic")

# Select content type
content_type = st.selectbox(
    "Content Type",
    [
        "LinkedIn Post",
        "Instagram Caption",
        "Twitter Post",
        "Professional Email",
        "Blog Outline"
    ]
)

# Select tone
tone = st.selectbox(
    "Choose Tone",
    [
        "Professional",
        "Funny",
        "Formal",
        "Friendly"
    ]
)

# Generate content
if st.button("Generate"):

    if topic.strip():

        prompt = f"""
        You are a professional content writer.

        Create a {content_type}.

        Topic: {topic}

        Tone: {tone}

        Generate engaging and useful content.
        """

        try:
            with st.spinner("Generating content..."):

                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )

            if response.text:
                st.subheader("Generated Content")
                st.write(response.text)
            else:
                st.warning("No content was returned.")

        except Exception as e:
            st.error(f"Generation failed: {e}")

    else:
        st.warning("Please enter a topic.")
