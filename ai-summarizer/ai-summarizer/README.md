# SummarizeAI - Advanced AI Text & Document Summarizer

A highly aesthetic, premium, and modular Python web application built using **Streamlit** and integrated with the **Groq API** (`llama-3.3-70b-versatile` model). 

Users can paste long-form text or upload documents (**TXT, PDF, or DOCX**) to instantly extract concise summaries, structured key bullet points, quantitative metrics tables, and deep strategic insights.

---

## ✨ Features

- **🚀 Lightning-Fast Summarization**: Utilizes Groq's supercharged `llama-3.3-70b-versatile` model.
- **📄 Multiformat Document Support**:
  - `.txt` (with intelligent encoding fallbacks)
  - `.pdf` (clean multi-page text extraction via `pypdf`)
  - `.docx` (extracts text from paragraphs and embedded tables via `python-docx`)
- **📊 Real-Time Document Statistics**: Computes word count, character count, sentence count, and an estimated reading time.
- **🎨 Premium responsive UI**: Implements glassmorphism, Google Fonts (`Outfit` & `Plus Jakarta Sans`), curated HSL color themes (violet/pink/indigo gradients), and responsive layout components.
- **⚙️ Deep Summarization Controls**:
  - **4 Formats**: Executive Summary, Key Points & Action Items, Comprehensive Analysis, TL;DR.
  - **3 Length Scales**: Short, Medium, Detailed.
  - **4 Tones**: Professional, Casual, Technical, Persuasive.
  - **Keyword Focus**: Steers the AI to isolate specific subjects.
  - **Custom Rules**: Appends custom logic (e.g. translation, specific summaries).
- **💾 Report Export**: Downloads reports as clean, structured Markdown files.
- **📜 Session History**: Keeps track of previous summaries during the active session for quick hot-loading.

---

## 🛠️ Project Structure

```
ai-summarizer/
├── .env                  # Active environment variables (API Key)
├── .env.example          # Template environment variable setup
├── requirements.txt      # List of dependencies
├── app.py                # Main Streamlit application orchestrator
└── utils/
    ├── __init__.py       # Package initialization
    ├── document_processor.py  # TXT, PDF, DOCX parsers and reading statistics
    ├── summarizer.py     # Groq API endpoint handlers and prompt matrices
    └── ui_components.py  # Premium custom CSS styling, grids, cards, and templates
```

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python 3.8 to 3.11 installed. 

### 2. Clone/Open Project
Open a command prompt or terminal in the project directory:
```bash
cd c:\Users\hasin\OneDrive\Documents\ai-summarizer
```

### 3. Install Dependencies
Install all required modules using `pip`:
```bash
pip install -r requirements.txt
```

### 4. Configure environment Variables
Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```
Open `.env` and fill in your **Groq API Key**:
```env
GROQ_API_KEY=gsk_your_actual_key_here
GROQ_MODEL=llama-3.3-70b-versatile
```
*Note: You can also paste your API Key directly in the web app's sidebar during execution.*

### 5. Launch the Streamlit Web Application
Execute the following command to start the local developer server:
```bash
streamlit run app.py
```
This will automatically open the web application in your default browser at `http://localhost:8501`.
