Multi-Purpose Gemini AI StudioA multi-tool Generative AI web application built with Python, Streamlit, and the Google Gemini API (google-genai). Originally prototyped in Google Colab (Gen_AI_Application_Google_Gemini_AI.ipynb), this project brings three distinct AI workflows into a unified, interactive web interface.FeaturesRole-Based AI AssistantDynamically adapts system prompts based on the selected persona: Tutor, Career Counselor, Smart Assistant, or General-Purpose AI.Ideal for structured concept explanations (e.g., machine learning fundamentals), career guidance, and everyday Q&A.Creative Writing StudioGenerates original creative content tailored to user-selected formats: Short Stories, Poems, Blog Essays, Scripts, and Quotes.AI CSV Data AnalyzerAllows users to upload any .csv dataset, preview sample rows interactively, and extract statistical summaries, feature relationships, and actionable insights using Gemini.Tech StackFrontend / UI: StreamlitLLM SDK: Google GenAI SDK (google-genai)Data Processing: PandasModel: Gemini Flash (gemini-3.6-flash / gemini-3.8-flash)Project Structure├── .streamlit/
│   └── secrets.toml        # Local API key configuration (ignored by Git)
├── app.py                  # Main Streamlit web application
├── requirements.txt        # Python dependencies
├── .gitignore              # Excludes secrets and local environment files
└── README.md               # Project documentation
Local Setup & Installation1. Clone the Repositorygit clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
2. Install Dependenciespip install -r requirements.txt
3. Configure Your Gemini API KeyCreate a .streamlit/secrets.toml file in the root directory and add your Google AI Studio API key:GEMINI_API_KEY = "YOUR_ACTUAL_GEMINI_API_KEY"
Note: Never commit .streamlit/secrets.toml to version control. Ensure it is listed in your .gitignore.4. Run the Applicationstreamlit run app.py
The app will launch locally at http://localhost:8501.Deployment (Streamlit Community Cloud)Push app.py, requirements.txt, and README.md to a public or private GitHub repository.Sign in to Streamlit Community Cloud and click Create app.Select your repository, branch (main), and main file path (app.py).Open Advanced settings $\rightarrow$ Secrets and paste:GEMINI_API_KEY = "YOUR_ACTUAL_GEMINI_API_KEY"
Click Deploy to generate your live .streamlit.app URL.
