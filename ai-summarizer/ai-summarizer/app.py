import streamlit as st
import os
from dotenv import load_dotenv

# Import our custom helper modules
from utils.document_processor import (
    extract_text_from_txt,
    extract_text_from_pdf,
    extract_text_from_docx,
    get_document_stats
)
from utils.summarizer import GroqSummarizer
from utils.ui_components import (
    inject_premium_styles,
    render_header,
    render_stats_grid,
    render_card_start,
    render_card_end,
    render_footer
)

# 1. Page Configuration and Initialization
st.set_page_config(
    page_title="SummarizeAI - Advanced Document Synthesis",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load variables from .env
load_dotenv()

# Inject modern styling stylesheet
inject_premium_styles()

# 2. Session State Management
if "summary_output" not in st.session_state:
    st.session_state.summary_output = None
if "insights_output" not in st.session_state:
    st.session_state.insights_output = None
if "document_text" not in st.session_state:
    st.session_state.document_text = ""
if "doc_stats" not in st.session_state:
    st.session_state.doc_stats = None
if "doc_name" not in st.session_state:
    st.session_state.doc_name = ""
if "summary_history" not in st.session_state:
    st.session_state.summary_history = []

# 3. Sidebar Configuration Layout
st.sidebar.markdown("### 🔑 API Authentication")

# API Key priority: Input in Sidebar > .env File
env_key = os.getenv("GROQ_API_KEY") or ""

if env_key.strip():
    st.sidebar.markdown(
        """
        <div style="background-color: rgba(16, 185, 129, 0.15); border: 1px solid rgb(16, 185, 129); padding: 10px 12px; border-radius: 8px; color: #34d399; font-weight: 600; font-size: 0.85rem; margin-bottom: 1rem;">
            🔒 Groq API Key loaded securely from system environment (.env)
        </div>
        """,
        unsafe_allow_html=True
    )
    override_key = st.sidebar.checkbox("Override with custom API Key?", value=False)
    if override_key:
        sidebar_key = st.sidebar.text_input(
            "Custom Groq API Key",
            type="password",
            placeholder="gsk_...",
            help="Enter a custom key starting with 'gsk_' to override the system key."
        )
    else:
        sidebar_key = ""
else:
    st.sidebar.markdown(
        """
        <div style="background-color: rgba(239, 68, 68, 0.15); border: 1px solid rgb(239, 68, 68); padding: 10px 12px; border-radius: 8px; color: #f87171; font-weight: 600; font-size: 0.85rem; margin-bottom: 1rem;">
            ⚠️ Groq API Key missing in system environment (.env)
        </div>
        """,
        unsafe_allow_html=True
    )
    sidebar_key = st.sidebar.text_input(
        "Groq API Key",
        type="password",
        placeholder="gsk_...",
        help="Enter your Groq API Key starting with 'gsk_'."
    )

active_api_key = sidebar_key if sidebar_key.strip() else env_key


st.sidebar.markdown("### ⚙️ Inference Settings")

# Model configuration
model_options = [
    "llama-3.3-70b-versatile",
    "llama3-70b-8192",
    "mixtral-8x7b-32768"
]
selected_model = st.sidebar.selectbox(
    "AI Model",
    options=model_options,
    index=0,
    help="Default recommended model is llama-3.3-70b-versatile for high reasoning quality."
)

# Inference parameters
temperature = st.sidebar.slider(
    "Temperature / Creativity",
    min_value=0.0,
    max_value=1.0,
    value=0.3,
    step=0.05,
    help="Lower values yield more factual, coherent summaries. Higher values allow creative language."
)

# Reset Button
if st.sidebar.button("🧹 Clear Workspace"):
    st.session_state.summary_output = None
    st.session_state.insights_output = None
    st.session_state.document_text = ""
    st.session_state.doc_stats = None
    st.session_state.doc_name = ""
    st.rerun()

# 4. Main Panel Layout
render_header()

# Create two columns for Split Dashboard Layout
col1, col2 = st.columns([5, 6], gap="large")

# --- COLUMN 1: INPUT AND PARAMETERS ---
with col1:
    render_card_start("Document Workspace", "📄")
    
    input_method = st.radio(
        "Choose Input Method",
        ["Upload Document File", "Paste Text Manually"],
        horizontal=True
    )
    
    document_parsed = False
    
    if input_method == "Upload Document File":
        uploaded_file = st.file_uploader(
            "Upload TXT, PDF or DOCX file (Max 20MB)",
            type=["txt", "pdf", "docx"],
            help="Files are processed locally and summarized securely via Groq API."
        )
        
        if uploaded_file is not None:
            file_bytes = uploaded_file.read()
            file_name = uploaded_file.name
            
            # Parse document based on file type
            try:
                if file_name.endswith(".txt"):
                    parsed_text = extract_text_from_txt(file_bytes)
                elif file_name.endswith(".pdf"):
                    parsed_text = extract_text_from_pdf(file_bytes)
                elif file_name.endswith(".docx"):
                    parsed_text = extract_text_from_docx(file_bytes)
                
                st.session_state.document_text = parsed_text
                st.session_state.doc_name = file_name
                document_parsed = True
                st.success(f"Successfully imported: {file_name}")
            except Exception as e:
                st.error(f"Error parsing file: {str(e)}")
                st.session_state.document_text = ""
                st.session_state.doc_name = ""
        else:
            # If no file uploaded, reset
            st.session_state.document_text = ""
            st.session_state.doc_name = ""
            
    else:
        # Manual copy paste input
        manual_text = st.text_area(
            "Paste your text below",
            height=250,
            placeholder="Type or paste the contents of your article, report, or notes here..."
        )
        st.session_state.document_text = manual_text
        st.session_state.doc_name = "Pasted Text"
        if manual_text.strip():
            document_parsed = True

    # Real-time metrics
    if document_parsed and st.session_state.document_text.strip():
        stats = get_document_stats(st.session_state.document_text)
        st.session_state.doc_stats = stats
        st.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)
        render_stats_grid(stats)
    
    render_card_end()
    
    # Summarization Presets Form
    render_card_start("Summarization Controls", "⚙️")
    
    summary_type = st.selectbox(
        "Summary Format",
        options=["Executive Summary", "Key Points & Action Items", "Comprehensive Analysis", "TL;DR"],
        index=0,
        help="Select the structural format of your generated summary."
    )
    
    target_length = st.select_slider(
        "Target Length",
        options=["Short", "Medium", "Detailed"],
        value="Medium",
        help="Short (~100-150 words), Medium (~250-400 words), Detailed (~500-800 words)."
    )
    
    tone_type = st.selectbox(
        "Writing Tone",
        options=["Professional", "Casual / Conversational", "Technical / Analytical", "Persuasive"],
        index=0,
        help="Tailor the style of vocabulary and sentence structures."
    )
    
    focus_keywords = st.text_input(
        "Focus Keywords (Optional)",
        placeholder="e.g. revenue, security guidelines, action items",
        help="Comma-separated topics the AI should prioritize during the analysis."
    )
    
    custom_instructions = st.text_area(
        "Custom Prompt Instructions (Optional)",
        height=75,
        placeholder="e.g. Translate output to French, write in the style of Steve Jobs, focus on financial statistics...",
        help="Specific guardrails or requests to append to the generation request."
    )
    
    # Primary CTA Button
    generate_btn = st.button("⚡ Generate Summary & Insights")
    
    render_card_end()

# --- COLUMN 2: SUMMARY OUTPUT PANEL ---
with col2:
    if generate_btn:
        if not active_api_key.strip():
            st.error("❌ Groq API key is missing! Please enter a valid API key in the sidebar or check your `.env` configuration.")
        elif not st.session_state.document_text.strip():
            st.error("❌ Workspace is empty! Please paste text or upload a document file to proceed.")
        else:
            # Instantiate client
            summarizer = GroqSummarizer(api_key=active_api_key, model=selected_model)
            
            # Spinners for API processing
            try:
                # Part 1: Core summary
                with st.spinner("🧠 Processing document context... Synthesis in progress..."):
                    summary_res = summarizer.summarize(
                        text=st.session_state.document_text,
                        summary_type=summary_type,
                        length=target_length,
                        tone=tone_type,
                        focus_keywords=focus_keywords,
                        custom_instructions=custom_instructions,
                        temperature=temperature
                    )
                    st.session_state.summary_output = summary_res
                
                # Part 2: Extract deep insights
                with st.spinner("💡 Conducting deep insights extraction & metric table layout..."):
                    insights_res = summarizer.extract_deep_insights(st.session_state.document_text)
                    st.session_state.insights_output = insights_res
                
                # Add to history list
                history_item = {
                    "doc_name": st.session_state.doc_name,
                    "summary_type": summary_type,
                    "summary": summary_res,
                    "insights": insights_res,
                    "stats": st.session_state.doc_stats
                }
                st.session_state.summary_history.insert(0, history_item)
                st.success("✨ Summary generated successfully!")
                
            except Exception as e:
                st.error(f"Failed to generate summary: {str(e)}")

    # Display Output Tab Section
    if st.session_state.summary_output:
        st.markdown("### 🏆 Synthesis Results")
        
        out_tabs = st.tabs(["📝 Executive Summary", "💡 Deep Insights & Analytics", "📁 Download & Export"])
        
        with out_tabs[0]:
            render_card_start(f"Generated {summary_type} ({tone_type} Tone)", "⚡")
            st.markdown(st.session_state.summary_output)
            render_card_end()
            
        with out_tabs[1]:
            render_card_start("Document Strategic Insights", "🔍")
            st.markdown(st.session_state.insights_output)
            render_card_end()
            
        with out_tabs[2]:
            render_card_start("Export Documents", "💾")
            st.write("Save your generated insights to your local machine as a well-structured Markdown document.")
            
            # Compile full markdown content
            stats_text = ""
            if st.session_state.doc_stats:
                s = st.session_state.doc_stats
                stats_text = (
                    f"| Metric | Value |\n"
                    f"| :--- | :--- |\n"
                    f"| File Name | {st.session_state.doc_name} |\n"
                    f"| Word Count | {s['words']:,} |\n"
                    f"| Reading Time | {s['reading_time_mins']}m {s['reading_time_seconds']}s |\n"
                    f"| Total Characters | {s['characters']:,} |\n"
                    f"| Sentences | {s['sentences']:,} |\n\n"
                )
                
            full_markdown = (
                f"# AI Summarization Report: {st.session_state.doc_name}\n\n"
                f"## 📊 Document Statistics\n"
                f"{stats_text}\n"
                f"## 📝 Executive Summary\n"
                f"**Format:** {summary_type} | **Tone:** {tone_type} | **Model:** {selected_model}\n\n"
                f"{st.session_state.summary_output}\n\n"
                f"## 💡 Deep Insights & Quantitative Analysis\n"
                f"{st.session_state.insights_output}\n\n"
                f"---\n*Report generated using SummarizeAI powered by Groq & llama-3.3-70b-versatile.*"
            )
            
            download_name = st.session_state.doc_name.rsplit(".", 1)[0] if "." in st.session_state.doc_name else st.session_state.doc_name
            download_filename = f"summary_report_{download_name.replace(' ', '_').lower()}.md"
            
            st.download_button(
                label="📥 Download Markdown Report (.md)",
                data=full_markdown,
                file_name=download_filename,
                mime="text/markdown"
            )
            
            # Show a nice code block preview
            with st.expander("👁️ View Raw Report Preview"):
                st.code(full_markdown, language="markdown")
                
            render_card_end()
            
    else:
        # Default Onboarding Display
        st.markdown("### 🏆 Output Workspace")
        
        render_card_start("Getting Started", "✨")
        st.write(
            """
            Welcome to **SummarizeAI**! This workspace will display your generated summaries, 
            quantitative metrics tables, and strategic deep insights as soon as you execute.
            
            **How to run a synthesis:**
            1. Make sure your **Groq API Key** is configured in the sidebar (either from `.env` or input directly).
            2. Paste text manually or upload a `.txt`, `.pdf`, or `.docx` file in the **Document Workspace**.
            3. Customize the summary presets inside **Summarization Controls** (length, tone, keywords).
            4. Click the **⚡ Generate Summary & Insights** button below the settings to synthesize!
            """
        )
        st.info("💡 Pro Tip: Use focus keywords to isolate financial projections, security guidelines, or specific names within massive reports.")
        render_card_end()

# --- SIDEBAR HISTORY TRACKING ACCORDION ---
if st.session_state.summary_history:
    st.sidebar.markdown("### 📜 Session History")
    for idx, item in enumerate(st.session_state.summary_history):
        btn_label = f"{idx+1}. {item['doc_name'][:20]} ({item['summary_type']})"
        if st.sidebar.button(btn_label, key=f"hist_{idx}"):
            st.session_state.summary_output = item["summary"]
            st.session_state.insights_output = item["insights"]
            st.session_state.doc_stats = item["stats"]
            st.session_state.doc_name = item["doc_name"]
            st.rerun()

render_footer()
