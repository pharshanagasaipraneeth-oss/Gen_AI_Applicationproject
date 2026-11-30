
import streamlit as st
import pandas as pd
from google import genai

# 1. Page configuration
st.set_page_config(
    page_title="Multi-Purpose Gemini AI Studio",
    layout="centered"
)

st.title("Multi-Purpose Gemini AI Studio")

# 2. Initialize Gemini Client
try:
    API_KEY = st.secrets["GEMINI_API_KEY"].strip()
    client = genai.Client(api_key=API_KEY)
    MODEL_ID = "gemini-3.5-flash-lite"

except Exception as e:
    st.error(f"Gemini configuration error: {e}")
    st.stop()


# 3. Common Gemini response function
def generate_response(prompt):

    try:
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=prompt
        )

        if response.text:
            return response.text

        return "No response was generated. Please try again."

    except Exception as e:
        st.error(f"Gemini API Error: {type(e).__name__}")
        st.code(str(e))
        return None


# 4. Sidebar navigation
app_mode = st.sidebar.selectbox(
    "Choose a Tool",
    [
        "Role-Based Assistant",
        "Creative Writing Studio",
        "CSV Data Analyzer"
    ]
)


# =====================================
# APP 1: ROLE-BASED AI ASSISTANT
# =====================================

if app_mode == "Role-Based Assistant":

    st.header("Role-Based AI Assistant")

    role = st.selectbox(
        "Select Role",
        ["Tutor", "Career Counselor", "Assistant", "General"]
    )

    query = st.text_area(
        "Enter your question or topic:"
    )

    if st.button("Generate Response"):

        if query.strip():

            if role == "Tutor":
                prompt = f"""
                You are a helpful tutor.
                Explain the following concept clearly with examples:

                {query}
                """

            elif role == "Career Counselor":
                prompt = f"""
                You are a professional career counselor.
                Provide useful career guidance for the following:

                {query}
                """

            elif role == "Assistant":
                prompt = f"""
                You are a smart AI assistant.
                Help with the following request:

                {query}
                """

            else:
                prompt = f"""
                You are a general-purpose AI assistant.
                Respond clearly to:

                {query}
                """

            with st.spinner("Thinking..."):

                result = generate_response(prompt)

                if result:
                    st.markdown(result)

        else:
            st.warning("Please enter a query.")


# =====================================
# APP 2: CREATIVE WRITING STUDIO
# =====================================

elif app_mode == "Creative Writing Studio":

    st.header("Creative Writing Generator")

    style = st.selectbox(
        "Select Format",
        ["Story", "Poem", "Blog", "Script", "Quote"]
    )

    topic = st.text_input(
        "Enter a topic or theme:"
    )

    if st.button("Write"):

        if topic.strip():

            prompts = {
                "Story": f"Write a creative short story about: {topic}",
                "Poem": f"Write a meaningful poem about: {topic}",
                "Blog": f"Write an informative blog about: {topic}",
                "Script": f"Write a creative script about: {topic}",
                "Quote": f"Generate meaningful quotes about: {topic}"
            }

            prompt = prompts[style]

            with st.spinner("Writing..."):

                result = generate_response(prompt)

                if result:
                    st.markdown(result)

        else:
            st.warning("Please enter a topic.")


# =====================================
# APP 3: AI CSV DATA ANALYZER
# =====================================

elif app_mode == "CSV Data Analyzer":

    st.header("AI CSV Data Analyzer")

    uploaded_file = st.file_uploader(
        "Upload a CSV file",
        type=["csv"]
    )

    max_rows = st.slider(
        "Number of sample rows to send to AI",
        min_value=5,
        max_value=50,
        value=10
    )

    task_description = st.text_input(
        "What insights do you want?",
        value="Give me key statistical insights and trends."
    )

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            st.write("### Data Preview")

            st.dataframe(df.head(max_rows))

            st.write("### Dataset Information")

            st.write("Rows:", df.shape[0])
            st.write("Columns:", df.shape[1])

            if st.button("Analyze Data"):

                csv_text = df.head(max_rows).to_csv(
                    index=False
                )

                prompt = f"""
                You are an expert data analyst.

                Analyze the following dataset.

                Dataset:
                {csv_text}

                Task:
                {task_description}

                Provide:
                1. Important observations
                2. Key trends
                3. Statistical insights
                4. Useful conclusions
                """

                with st.spinner("Analyzing dataset..."):

                    result = generate_response(prompt)

                    if result:
                        st.markdown(result)

        except Exception as e:
            st.error(f"CSV processing error: {e}")
