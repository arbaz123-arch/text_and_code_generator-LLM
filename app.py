import streamlit as st
from google import genai
from google.genai import types

# Load Gemini API key
api_key = st.secrets["GEMINI_API_KEY"]

# Create Geminmlit i client
client = genai.Client(api_key=api_key)

st.title("LLM Generator (Code + Text) - Gemini Free API")

# Select mode/language
language = st.selectbox("Select Output Type", ["Python", "Java", "C++", "Text"])

# Input task
task = st.text_area("Enter your task or question")

if st.button("Generate"):
    if not task.strip():
        st.warning("⚠️ Please enter a prompt first!")
    else:
        # Build prompt based on user choice
        if language == "Text":
            prompt = f"Explain in simple words: {task}"
        else:
            prompt = f"Write a {language} program to: {task}"

        # Call Gemini API
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                thinking_config=types.ThinkingConfig(thinking_budget=0)
            )
        )

        # Extract text safely
        output = response.text or "⚠️ No response generated"

        # Display dynamically
        if language == "Text":
            st.subheader("📝 Generated Explanation")
            st.write(output)
        else:
            st.subheader(f"💻 Generated {language} Code")
            st.code(output, language=language.lower())

