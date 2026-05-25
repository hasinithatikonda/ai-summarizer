import streamlit as st

def inject_premium_styles():
    """
    Injects custom CSS to style the Streamlit interface with a premium, modern design.
    Features:
    - Custom typography ('Outfit' Google Font)
    - Dark-mode friendly, curated HSL color palette (violet/indigo accents, glassmorphic cards)
    - Customized Streamlit metrics, buttons, and text areas.
    - Soft hover transitions and micro-animations.
    """
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');

    /* Global Typography & Font Overrides */
    html, body, [class*="css"], .stApp {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }
    
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em !important;
    }

    /* Main App Custom Background & Layout */
    .stApp {
        background-color: #f8fafc;
        color: #0f172a;
    }

    /* Premium Header Banner Custom Styles */
    .header-banner {
        background: linear-gradient(135deg, #4f46e5 0%, #6366f1 50%, #3b82f6 100%);
        padding: 2.5rem 2rem;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px rgba(79, 70, 229, 0.15);
        border: 1px solid rgba(255, 255, 255, 0.15);
        position: relative;
        overflow: hidden;
    }
    
    .header-banner::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.08) 0%, transparent 60%);
        pointer-events: none;
    }

    .header-title {
        color: #ffffff !important;
        font-size: 2.8rem !important;
        margin: 0 !important;
        font-weight: 800 !important;
        text-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }

    .header-subtitle {
        color: rgba(255, 255, 255, 0.9) !important;
        font-size: 1.1rem !important;
        margin-top: 0.5rem !important;
        font-weight: 400 !important;
    }

    /* Sidebar Premium Custom Styling (Light Theme) */
    section[data-testid="stSidebar"] {
        background-color: #f1f5f9 !important;
        border-right: 1px solid rgba(0, 0, 0, 0.08) !important;
    }
    
    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: #334155 !important;
    }
    
    section[data-testid="stSidebar"] .stMarkdown h3 {
        color: #4f46e5 !important;
        border-bottom: 2px solid rgba(79, 70, 229, 0.1);
        padding-bottom: 0.5rem;
    }

    /* Custom Light Theme Metric Cards */
    .metric-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
        gap: 1rem;
        margin-bottom: 1.5rem;
    }

    .metric-card {
        background: #ffffff;
        border: 1px solid rgba(0, 0, 0, 0.05);
        border-radius: 16px;
        padding: 1.25rem;
        text-align: center;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.03);
    }

    .metric-card:hover {
        transform: translateY(-4px);
        border-color: rgba(79, 70, 229, 0.4);
        box-shadow: 0 8px 25px rgba(79, 70, 229, 0.1);
    }

    .metric-value {
        font-family: 'Outfit', sans-serif;
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #4f46e5 0%, #db2777 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.25rem;
    }

    .metric-label {
        font-size: 0.85rem;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        font-weight: 500;
    }

    /* Styled Container Cards */
    .glass-card {
        background: #ffffff;
        border: 1px solid rgba(0, 0, 0, 0.06);
        border-radius: 18px;
        padding: 1.75rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.02);
    }
    
    .card-title {
        color: #4f46e5 !important;
        font-size: 1.3rem !important;
        margin-bottom: 1rem !important;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    /* Custom Buttons Styling */
    .stButton>button {
        background: linear-gradient(135deg, #4f46e5 0%, #6366f1 100%) !important;
        color: white !important;
        border: none !important;
        padding: 0.5rem 1.5rem !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        font-family: 'Outfit', sans-serif !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 4px 12px rgba(79, 70, 229, 0.2) !important;
        width: 100%;
        text-align: center;
    }

    .stButton>button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 20px rgba(79, 70, 229, 0.35) !important;
        background: linear-gradient(135deg, #4338ca 0%, #4f46e5 100%) !important;
    }
    
    .stButton>button:active {
        transform: translateY(0px) !important;
    }

    /* Text Area Styling */
    div[data-baseweb="textarea"], div[data-baseweb="input"] {
        background-color: #ffffff !important;
        border: 1px solid rgba(0, 0, 0, 0.12) !important;
        border-radius: 12px !important;
        color: #0f172a !important;
        transition: all 0.2s ease;
    }
    
    div[data-baseweb="textarea"]:focus-within, div[data-baseweb="input"]:focus-within {
        border-color: #4f46e5 !important;
        box-shadow: 0 0 0 1px #4f46e5 !important;
    }

    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #f1f5f9;
        padding: 6px;
        border-radius: 12px;
        border: 1px solid rgba(0, 0, 0, 0.05);
    }

    .stTabs [data-baseweb="tab"] {
        height: 40px;
        white-space: nowrap;
        background-color: transparent;
        border-radius: 8px;
        color: #64748b;
        font-family: 'Outfit', sans-serif;
        font-weight: 500;
        padding: 0 16px;
        transition: all 0.2s ease;
    }

    .stTabs [data-baseweb="tab"]:hover {
        color: #0f172a;
        background-color: rgba(0, 0, 0, 0.02);
    }

    .stTabs [aria-selected="true"] {
        background-color: rgba(79, 70, 229, 0.1) !important;
        color: #4f46e5 !important;
        font-weight: 600 !important;
    }

    /* Expanders Styling */
    .stExpander {
        border: 1px solid rgba(0, 0, 0, 0.06) !important;
        border-radius: 12px !important;
        background-color: #ffffff !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.01) !important;
    }

    /* File uploader container */
    div[data-testid="stFileUploader"] {
        border: 2px dashed rgba(79, 70, 229, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        background: #ffffff;
        transition: all 0.3s ease;
    }
    
    div[data-testid="stFileUploader"]:hover {
        border-color: #4f46e5;
        background: rgba(79, 70, 229, 0.02);
    }
    
    /* Footer Style */
    .footer {
        text-align: center;
        padding: 2rem 0;
        color: #64748b;
        font-size: 0.85rem;
        border-top: 1px solid rgba(0, 0, 0, 0.06);
        margin-top: 4rem;
    }
    .footer a {
        color: #4f46e5;
        text-decoration: none;
    }
    .footer a:hover {
        text-decoration: underline;
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def render_header():
    """
    Renders a stunning custom CSS header banner.
    """
    html = """
    <div class="header-banner">
        <h1 class="header-title">✨ SummarizeAI</h1>
        <p class="header-subtitle">Transform long-form text and complex documents into high-impact insights using Groq llama-3.3-70b-versatile</p>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def render_stats_grid(stats: dict):
    """
    Renders a beautiful grid of metrics for the uploaded document text.
    """
    html = f"""
    <div class="metric-grid">
        <div class="metric-card">
            <div class="metric-value">{stats['words']:,}</div>
            <div class="metric-label">Words</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">{stats['reading_time_mins']}m {stats['reading_time_seconds']}s</div>
            <div class="metric-label">Est. Read Time</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">{stats['characters']:,}</div>
            <div class="metric-label">Characters</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">{stats['sentences']:,}</div>
            <div class="metric-label">Sentences</div>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def render_card_start(title: str, emoji: str = "📝"):
    """
    Helper to render the HTML starting tag of a premium card container.
    """
    st.markdown(
        f"""
        <div class="glass-card">
            <h3 class="card-title">{emoji} {title}</h3>
            <div>
        """, 
        unsafe_allow_html=True
    )

def render_card_end():
    """
    Helper to render the HTML ending tag of a card container.
    """
    st.markdown(
        """
            </div>
        </div>
        """, 
        unsafe_allow_html=True
    )

def render_footer():
    """
    Renders a premium centered footer with link styling.
    """
    html = """
    <div class="footer">
        <p>Built with ❤️ by Antigravity AI using Python, Streamlit, and Groq API.</p>
        <p>Powered by <code>llama-3.3-70b-versatile</code> for lightning-fast, detailed text synthesis.</p>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)
