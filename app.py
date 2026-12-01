
import streamlit as st
import pandas as pd
from google import genai

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Multi-Purpose Gemini AI Studio",
    page_icon="🤖",
    layout="wide"
)

# ---------------- GEMINI CONFIGURATION ----------------

MODEL_ID = "gemini-3.5-flash-lite"

try:
    api_key = st.secrets["GEMINI_API_KEY"].strip()

    if not api_key:
        st.error("Gemini API key is empty. Please update Streamlit Secrets.")
        st.stop()

    client = genai.Client(api_key=api_key)

except KeyError:
    st.error(
        "GEMINI_API_KEY not found. "
        "Please add it in Streamlit Cloud → Settings → Secrets."
    )
    st.stop()

except Exception as e:
    st.error(f"API configuration error: {e}")
    st.stop()


# ---------------- GEMINI RESPONSE FUNCTION ----------------

def generate_response(prompt):

    try:
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=prompt
        )

        if response.text:
            return response.text

        return "No response generated. Please try again."

    except Exception as e:
        error_message = str(e)

        if "401" in error_message or "UNAUTHENTICATED" in error_message:
            return (
                "API Authentication Error: Your Gemini API key is invalid. "
                "Please create a fresh key in Google AI Studio and update "
                "GEMINI_API_KEY in Streamlit Secrets."
            )

        elif "403" in error_message or "PERMISSION_DENIED" in error_message:
            return (
                "Permission Error: Check whether the Gemini API is enabled "
                "and your API key has the required permissions."
            )

        elif "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
            return (
                "API quota or rate limit exceeded. Please check your "
                "Google AI Studio usage and billing limits."
            )

        else:
            return f"Gemini API Error: {error_message}"


# ---------------- APPLICATION TITLE ----------------

st.title("🤖 Multi-Purpose Gemini AI Studio")

st.write(
    "An AI-powered application built using Google Gemini API "
    "for assistance, creative writing and CSV data analysis."
)

st.divider()


# ---------------- SIDEBAR ----------------

st.sidebar.title("🚀 AI Studio")

option = st.sidebar.radio(
    "Choose an Application",
    [
        "Role-Based Assistant",
        "Creative Writing",
        "CSV Data Analyzer"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Powered by Google Gemini AI"
)


# =====================================================
# 1. ROLE-BASED ASSISTANT
# =====================================================

if option == "Role-Based Assistant":

    st.header("💬 Role-Based AI Assistant")

    role = st.selectbox(
        "Select Assistant Role",
        [
            "Tutor",
            "Career Counselor",
            "Assistant",
            "General"
        ]
    )

    user_input = st.text_area(
        "Enter your question",
        placeholder="Ask anything..."
    )

    if st.button("Generate Response", key="assistant"):

        if user_input.strip():

            prompt = f"""
            You are an intelligent AI assistant.

            Your assigned role is: {role}

            Answer the following question clearly and helpfully.

            User Question:
            {user_input}
            """

            with st.spinner("Gemini is generating your response..."):

                result = generate_response(prompt)

            st.subheader("AI Response")
            st.markdown(result)

        else:
            st.warning("Please enter a question.")


# =====================================================
# 2. CREATIVE WRITING
# =====================================================

elif option == "Creative Writing":

    st.header("✍️ AI Creative Writing Studio")

    writing_type = st.selectbox(
        "Select Writing Type",
        [
            "Story",
            "Poem",
            "Blog",
            "Script",
            "Quote"
        ]
    )

    topic = st.text_input(
        "Enter your Topic",
        placeholder="Example: Artificial Intelligence"
    )

    tone = st.selectbox(
        "Select Writing Tone",
        [
            "Professional",
            "Creative",
            "Informative",
            "Funny",
            "Inspirational"
        ]
    )

    if st.button("Generate Content", key="writing"):

        if topic.strip():

            prompt = f"""
            You are a professional creative writer.

            Writing Type: {writing_type}
            Topic: {topic}
            Tone: {tone}

            Generate original, engaging and well-structured content.
            """

            with st.spinner("Creating your content..."):

                result = generate_response(prompt)

            st.subheader("Generated Content")
            st.markdown(result)

        else:
            st.warning("Please enter a topic.")


# =====================================================
# 3. CSV DATA ANALYZER
# =====================================================

elif option == "CSV Data Analyzer":

    st.header("📊 AI CSV Data Analyzer")

    st.write(
        "Upload a CSV file and ask Gemini questions "
        "about your dataset."
    )

    uploaded_file = st.file_uploader(
        "Upload your CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            st.success("CSV file uploaded successfully!")

            st.subheader("Dataset Preview")

            st.dataframe(df.head(10), use_container_width=True)

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Total Rows", df.shape[0])

            with col2:
                st.metric("Total Columns", df.shape[1])

            st.subheader("Dataset Information")

            st.write("Column Names:", list(df.columns))

            st.write("Missing Values:")

            st.dataframe(
                df.isnull().sum().rename("Missing Values")
            )

            question = st.text_area(
                "Ask a question about your dataset",
                placeholder="Example: Explain the important patterns in this dataset."
            )

            if st.button("Analyze Dataset", key="csv"):

                if question.strip():

                    # Limit data sent to the API
                    sample_df = df.head(100)

                    csv_data = sample_df.to_csv(index=False)

                    prompt = f"""
                    You are an expert data analyst.

                    Analyze the following CSV dataset.

                    Dataset shape:
                    {df.shape}

                    Column names:
                    {list(df.columns)}

                    Dataset sample (maximum 100 rows):
                    {csv_data}

                    User Question:
                    {question}

                    Provide a clear explanation with useful
                    observations and insights.

                    If the sample is insufficient to answer,
                    mention this limitation.
                    """

                    with st.spinner("Analyzing your dataset..."):

                        result = generate_response(prompt)

                    st.subheader("Analysis Results")

                    st.markdown(result)

                else:
                    st.warning("Please enter a question.")

        except Exception as e:
            st.error(f"Unable to read CSV file: {e}")


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Multi-Purpose Gemini AI Studio | Powered by Google Gemini API"
)
