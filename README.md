# 🤖 Generative AI Application using Google Gemini AI

## 📌 Project Overview

The **Generative AI Application** is an AI-powered application developed using Google's Gemini AI model. It demonstrates how Generative AI and Prompt Engineering can be used to perform different tasks, including role-based conversations, creative content generation, and dataset analysis.

This project integrates Google Gemini API to generate intelligent, context-aware responses based on user prompts.

## 🚀 Features

### 1. AI Chatbot – Role-Based Assistant
- **AI Tutor:** Explains technical and non-technical concepts in a simple and understandable way.
- **Career Counselor:** Provides career guidance and suggestions to students.
- **AI Assistant:** Helps users with general queries and requests.
- Generates responses dynamically using Google Gemini AI.

### 2. Creative Writing
Generates different types of creative content based on user input.

Supported writing styles:
- **Story Generation:** Creates short stories based on a given topic.
- **Poem Generation:** Generates poems on different themes.
- **Blog / Essay Generation:** Creates informative content on selected topics.
- **Script Generation:** Generates written scripts and articles.
- **Quote Generation:** Creates meaningful quotes based on a topic.

### 3. AI-Powered Data Analysis
- Reads datasets in CSV format using Pandas.
- Extracts sample records from the dataset.
- Converts dataset information into a prompt.
- Uses Google Gemini AI to analyze the data.
- Generates insights based on user instructions.

## 🛠️ Technologies Used

- Python
- Google Gemini AI API
- Generative AI
- Prompt Engineering
- Google Generative AI Library
- Pandas
- Streamlit
- Google Colab
- GitHub

## 📂 Project Structure

```text
Gen_AI_Application/
│
├── app.py
├── Gen_AI_Application_Google_Gemini_AI.ipynb
├── requirements.txt
│
└── .streamlit/
    └── secrets.toml
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Step 2: Navigate to the Project Folder

```bash
cd Gen_AI_Application
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Google Gemini API Key

1. Generate an API key from Google AI Studio.
2. Create a `.streamlit` folder in your project directory.
3. Inside it, create a file named `secrets.toml`.
4. Add your API key:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

**Important:** Never upload your API key or `secrets.toml` file to GitHub.

### Step 5: Run the Streamlit Application

```bash
streamlit run app.py
```

## 📊 Project Workflow

1. User selects a task or enters a prompt.
2. The application prepares a suitable prompt based on the selected functionality.
3. The prompt is sent to the Google Gemini API.
4. Gemini AI processes the request.
5. The generated response or data insights are displayed to the user.

## 🎯 Learning Outcomes

- Understanding Generative AI and Large Language Models (LLMs).
- Working with Google Gemini API.
- Implementing Prompt Engineering techniques.
- Building role-based AI assistants.
- Generating creative content using AI.
- Performing AI-powered CSV data analysis.
- Integrating Generative AI with Python applications.

## 🔮 Future Enhancements

- Add conversational chat history.
- Support multiple file formats such as Excel and PDF.
- Implement advanced data visualization.
- Add more AI assistant roles.
- Improve the user interface and response handling.

## 👨‍💻 Author

**Harsha**

MSc Computer Science

## ⭐ Acknowledgement

This project was developed as a practical implementation of Generative AI concepts using Python and Google's Gemini AI API.
