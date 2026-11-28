import streamlit as st
import pandas as pd
from google import genai

# 1. Initialize Gemini Client securely using Streamlit Secrets
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
MODEL_ID = "gemini-3.6-flash"

st.set_page_config(page_title="Multi-Purpose Gemini AI Studio", layout="centered")
st.title("Multi-Purpose Gemini AI Studio")

# Sidebar navigation for the 3 apps in your notebook
app_mode = st.sidebar.selectbox(
    "Choose a Tool",
    ["Role-Based Assistant", "Creative Writing Studio", "CSV Data Analyzer"]
)

# --- APP 1: ROLE-BASED ASSISTANT ---
if app_mode == "Role-Based Assistant":
    st.header("Role-Based AI Assistant")
    role = st.selectbox("Select Role", ["Tutor", "Career Counselor", "Assistant", "General"])
    query = st.text_area("Enter your question or topic:")

    if st.button("Generate Response"):
        if query:
            role_key = role.lower()
            if role_key == "tutor":
                prompt = f"You are a helpful tutor. Explain the following concept clearly:\n{query}"
            elif role_key == "career counselor":
                prompt = f"You are a career counselor. Advise a student interested in:\n{query}"
            elif role_key == "assistant":
                prompt = f"You are a smart assistant. Help with the following request:\n{query}"
            else:
                prompt = f"You are a general-purpose AI. Respond to:\n{query}"

            with st.spinner("Thinking..."):
                response = client.models.generate_content(model=MODEL_ID, contents=prompt)
                st.markdown(response.text)
        else:
            st.warning("Please enter a query.")

# --- APP 2: CREATIVE WRITING ---
elif app_mode == "Creative Writing Studio":
    st.header("Creative Writing Generator")
    style = st.selectbox("Select Format", ["Story", "Poem", "Blog", "Script", "Quote"])
    topic = st.text_input("Enter a topic or theme:")

    if st.button("Write"):
        if topic:
            prompts = {
                "story": f"Write a short story about: {topic}",
                "poem": f"Write a poem on the theme: {topic}",
                "blog": f"Write an essay on the topic: {topic}",
                "script": f"Write a script on the topic: {topic}",
                "quote": f"Write a quote about: {topic}"
            }
            prompt = prompts.get(style.lower(), f"Write a short story about: {topic}")

            with st.spinner("Writing..."):
                response = client.models.generate_content(model=MODEL_ID, contents=prompt)
                st.markdown(response.text)
        else:
            st.warning("Please enter a topic.")

# --- APP 3: DATA ANALYSIS APP ---
elif app_mode == "CSV Data Analyzer":
    st.header("AI CSV Data Analyzer")
    uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])
    max_rows = st.slider("Number of sample rows to send to AI", min_value=5, max_value=50, value=10)
    task_description = st.text_input("What insights do you want?", value="Give me key statistical insights and trends.")

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.write("**Data Preview:**")
        st.dataframe(df.head(max_rows))

        if st.button("Analyze Data"):
            csv_text = df.head(max_rows).to_csv(index=False)
            prompt = f"""You are a data analyst. Analyze the following dataset and respond to the task below.

Dataset (first {max_rows} rows):
{csv_text}

Task:
{task_description}"""

            with st.spinner("Analyzing dataset..."):
                response = client.models.generate_content(model=MODEL_ID, contents=prompt)
                st.markdown(response.text)