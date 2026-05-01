import streamlit as st
import pickle
import pandas as pd
import requests
from rapidfuzz import process
from dotenv import load_dotenv
import os


# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="cinereco | The Archive",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# CSS STYLING — Ultra-Premium Emerald Cinematic Experience
# ==========================================
def inject_custom_css():
    st.markdown("""
    <style>
        /* ── Google Fonts ── */
        @import url('https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@400;700;900&family=Outfit:wght@200;300;400;500;600&family=DM+Sans:ital,wght@0,400;1,400&display=swap');

        /* ─────────────────────────────────────────
           ROOT TOKENS & DESIGN SYSTEM
        ───────────────────────────────────────── */
        :root {
            --bg-void:     #020617;
            --bg-card:     rgba(15, 23, 42, 0.8);
            --bg-glass:    rgba(255, 255, 255, 0.03);
            --emerald:     #10B981;
            --emerald-glow: rgba(16, 185, 129, 0.4);
            --emerald-dim:  rgba(16, 185, 129, 0.15);
            --text-prime:  #F8FAFC;
            --text-sub:    #94A3B8;
            --text-muted:  #475569;
            --accent-blue: #0EA5E9;
            --glass-border: rgba(255, 255, 255, 0.08);
            --transition:  all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
        }

        /* ─────────────────────────────────────────
           GLOBAL RESET & ANIMATED BACKGROUND
        ───────────────────────────────────────── */
        html, body, .stApp {
            background-color: var(--bg-void) !important;
            color: var(--text-prime);
            font-family: 'Outfit', sans-serif;
        }

        /* Animated Emerald Aurora Background Effect */
        .stApp::before {
            content: '';
            position: fixed;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle at 50% 50%, 
                rgba(16, 185, 129, 0.06) 0%, 
                rgba(14, 165, 233, 0.04) 30%, 
                transparent 60%);
            z-index: -1;
            animation: auroraRotate 35s linear infinite;
            pointer-events: none;
        }

        @keyframes auroraRotate {
            from { transform: rotate(0deg); }
            to { transform: rotate(360deg); }
        }

        /* Hide Streamlit elements */
        #MainMenu, footer, header { visibility: hidden; }
        .block-container {
            padding-top: 5rem !important;
            max-width: 1300px;
        }

        /* Custom Scrollbar */
        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-track { background: var(--bg-void); }
        ::-webkit-scrollbar-thumb { 
            background: var(--glass-border); 
            border-radius: 10px;
        }
        ::-webkit-scrollbar-thumb:hover { background: var(--emerald-dim); }

        /* ─────────────────────────────────────────
           NAVBAR
        ───────────────────────────────────────── */
        .nav-container {
            position: fixed;
            top: 0; left: 0; right: 0;
            height: 80px;
            background: rgba(2, 6, 23, 0.9);
            backdrop-filter: blur(25px);
            -webkit-backdrop-filter: blur(25px);
            z-index: 9999;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 4rem;
            border-bottom: 1px solid var(--glass-border);
        }
        .nav-logo {
            font-family: 'Cinzel Decorative', serif;
            font-size: 1.7rem;
            font-weight: 900;
            color: var(--emerald);
            letter-spacing: 0.2em;
            text-transform: lowercase;
            text-decoration: none;
        }
        .nav-links {
            display: flex;
            gap: 2.5rem;
        }
        .nav-link {
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.3em;
            color: var(--text-sub);
            transition: var(--transition);
            cursor: pointer;
            text-decoration: none;
        }
        .nav-link:hover {
            color: var(--emerald);
            text-shadow: 0 0 15px var(--emerald-glow);
        }

        /* ─────────────────────────────────────────
           HERO SECTION
        ───────────────────────────────────────── */
        .hero-section {
            text-align: center;
            padding: 7rem 0 3.5rem;
        }
        .hero-title {
            font-family: 'Cinzel Decorative', serif;
            font-size: clamp(3rem, 9vw, 8rem);
            font-weight: 900;
            line-height: 1;
            margin-bottom: 1.5rem;
            background: linear-gradient(180deg, #FFFFFF 0%, #64748B 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -0.01em;
            animation: fadeInDown 1.5s ease-out;
            text-transform: lowercase;
        }
        .hero-subtitle {
            font-size: 1rem;
            color: var(--text-sub);
            font-weight: 300;
            letter-spacing: 0.5em;
            text-transform: uppercase;
            animation: fadeInUp 1.5s ease-out;
        }

        @keyframes fadeInDown {
            from { opacity: 0; transform: translateY(-50px); }
            to { opacity: 1; transform: translateY(0); }
        }
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(50px); }
            to { opacity: 1; transform: translateY(0); }
        }
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }

        /* ─────────────────────────────────────────
           SEARCH BOX
        ───────────────────────────────────────── */
        .search-wrapper {
            max-width: 700px;
            margin: 0 auto 5rem;
            animation: fadeIn 2s ease-out;
        }
        
        /* Input Styling */
        .stTextInput input {
            background: var(--bg-glass) !important;
            border: 1px solid var(--glass-border) !important;
            border-radius: 20px !important;
            padding: 1.4rem 1.8rem !important;
            font-size: 1.1rem !important;
            color: white !important;
            backdrop-filter: blur(20px);
            transition: var(--transition) !important;
        }
        .stTextInput input:focus {
            border-color: var(--emerald) !important;
            box-shadow: 0 0 50px var(--emerald-dim) !important;
        }

        /* Button Styling */
        .stButton button {
            background: linear-gradient(135deg, var(--emerald) 0%, #065F46 100%) !important;
            color: white !important;
            font-weight: 700 !important;
            border-radius: 20px !important;
            padding: 0.9rem 2.5rem !important;
            border: none !important;
            transition: var(--transition) !important;
            text-transform: uppercase;
            letter-spacing: 0.2em;
            width: 100% !important;
            box-shadow: 0 10px 25px rgba(0,0,0,0.4) !important;
        }
        .stButton button:hover {
            transform: translateY(-4px);
            box-shadow: 0 15px 35px rgba(16, 185, 129, 0.3) !important;
        }

        /* ─────────────────────────────────────────
           MOVIE CARDS
        ───────────────────────────────────────── */
        .movie-card {
            position: relative;
            border-radius: 28px;
            overflow: hidden;
            background: var(--bg-card);
            border: 1px solid var(--glass-border);
            transition: var(--transition);
            aspect-ratio: 2/3;
            cursor: pointer;
            backdrop-filter: blur(15px);
            margin-bottom: 2rem;
        }
        
        .movie-card:hover {
            transform: scale(1.06) translateY(-15px);
            border-color: var(--emerald);
            box-shadow: 0 40px 80px rgba(0, 0, 0, 0.9), 0 0 40px var(--emerald-dim);
        }
        
        .movie-poster {
            width: 100%;
            height: 100%;
            object-fit: cover;
            transition: var(--transition);
        }
        
        .movie-card:hover .movie-poster {
            filter: brightness(0.3) saturate(1.2) scale(1.1);
        }
        
        .card-content {
            position: absolute;
            inset: 0;
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
            padding: 3rem 1.8rem;
            background: linear-gradient(0deg, rgba(2,6,23,0.95) 0%, transparent 60%);
            opacity: 0;
            transition: var(--transition);
            pointer-events: none;
        }
        
        .movie-card:hover .card-content {
            opacity: 1;
        }
        
        .movie-title-text {
            font-size: 1.3rem;
            font-weight: 600;
            color: white;
            line-height: 1.1;
            margin-bottom: 0.6rem;
        }
        
        .movie-type {
            font-size: 0.8rem;
            color: var(--emerald);
            text-transform: uppercase;
            letter-spacing: 0.2em;
        }

        /* ─────────────────────────────────────────
           FOOTER
        ───────────────────────────────────────── */
        .site-footer {
            margin-top: 10rem;
            padding: 6rem 2rem;
            border-top: 1px solid var(--glass-border);
            text-align: center;
            background: rgba(0,0,0,0.4);
        }
        .footer-logo {
            font-family: 'Cinzel Decorative', serif;
            font-size: 1.3rem;
            color: var(--emerald);
            margin-bottom: 1.5rem;
            letter-spacing: 0.3em;
            text-transform: lowercase;
        }
        .copyright {
            color: var(--text-muted);
            font-size: 0.8rem;
            letter-spacing: 0.15em;
            text-transform: uppercase;
        }

    </style>
    """, unsafe_allow_html=True)


# ==========================================
# BACKEND LOGIC
# ==========================================
@st.cache_resource
def load_data():
    try:
        movies = pickle.load(open('movies.pkl', 'rb'))
        similarity = pickle.load(open('similarity.pkl', 'rb'))
        return movies, similarity
    except FileNotFoundError:
        st.error("Missing data files. Please ensure movies.pkl and similarity.pkl are in the root directory.")
        return None, None

movies, similarity = load_data()

load_dotenv()
API_KEY = os.getenv("API_KEY") 

def fetch_poster(movie_title):
    """Fetch TMDB poster URL with enhanced fallback."""
    url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_title}"
    try:
        data = requests.get(url, timeout=5).json()
        if data.get('results'):
            poster_path = data['results'][0].get('poster_path')
            if poster_path:
                return "https://image.tmdb.org/t/p/w500/" + poster_path
        raise Exception("No results")
    except Exception:
        clean_title = movie_title.replace(' ', '+')
        return f"https://placehold.co/500x750/020617/10B981?text={clean_title}"

def find_closest_movie(movie_name):
    if movies is None: return None
    movie_list = movies['title'].tolist()
    match = process.extractOne(movie_name, movie_list)
    return match[0] if match else None

def recommend(movie):
    if movies is None or similarity is None: return [], []
    movie = movie.lower()
    if movie not in movies['title'].values:
        return [], []
    idx = movies[movies['title'] == movie].index[0]
    distances = similarity[idx]
    movie_list = sorted(enumerate(distances), key=lambda x: x[1], reverse=True)[1:6]
    names, posters = [], []
    for i, _ in movie_list:
        title = movies.iloc[i].title
        names.append(title)
        posters.append(fetch_poster(title))
    return names, posters


# ==========================================
# UI COMPONENTS
# ==========================================

def render_navbar():
    st.markdown("""
        <div class="nav-container">
            <a href="#" class="nav-logo">cinereco</a>
            <div class="nav-links">
                <a href="#" class="nav-link">Discover</a>
                <a href="#" class="nav-link">Archive</a>
                <a href="#" class="nav-link">About</a>
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_hero():
    st.markdown("""
        <div class="hero-section">
            <h1 class="hero-title">cinereco</h1>
            <p class="hero-subtitle">The Editorial Index of Moving Pictures</p>
        </div>
    """, unsafe_allow_html=True)

def render_movie_card(title, poster_url, idx):
    card_html = f"""
    <div class="movie-card">
        <img src="{poster_url}" class="movie-poster" alt="{title}">
        <div class="card-content">
            <div class="movie-type">Selection {idx+1}</div>
            <div class="movie-title-text">{title.title()}</div>
        </div>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)

def render_footer():
    st.markdown("""
        <div class="site-footer">
            <div class="footer-logo">cinereco</div>
            <div class="copyright">© 2024 cinereco | Archival Metadata Index | v1.0</div>
        </div>
    """, unsafe_allow_html=True)


# ==========================================
# MAIN APP FLOW
# ==========================================

inject_custom_css()
render_navbar()
render_hero()

# Search Bar Section
_, search_col, _ = st.columns([1, 1.8, 1])

with search_col:
    st.markdown("<div class='search-wrapper'>", unsafe_allow_html=True)
    search_input = st.text_input(
        "Search Field",
        placeholder="Which film defined your mood today?",
        label_visibility="collapsed"
    )
    st.markdown("<div style='height: 1.5rem'></div>", unsafe_allow_html=True)
    search_btn = st.button("Generate Recommendations", key="main_search_btn")
    st.markdown("</div>", unsafe_allow_html=True)

# Results Flow
if search_btn or (search_input and search_input.strip() != ""):
    if not search_input.strip():
        st.info("Please enter a film title to begin.")
    else:
        closest = find_closest_movie(search_input.strip().lower())
        
        if not closest:
            st.warning("That title remains elusive in our archive. Try another?")
        else:
            if search_input.strip().lower() != closest.lower():
                st.markdown(f"<div style='text-align: center; color: var(--emerald); font-size: 0.85rem; margin-bottom: 2rem; letter-spacing: 0.2em;'>RECOGNIZING: <strong>{closest.upper()}</strong></div>", unsafe_allow_html=True)
            
            st.markdown(f"<div style='text-align: center; font-size: 1.4rem; font-weight: 200; margin-bottom: 4rem; letter-spacing: 0.2em; color: var(--text-sub)'>FILMS RESONATING WITH <span style='color: white; font-weight: 600;'>{closest.upper()}</span></div>", unsafe_allow_html=True)
            
            with st.spinner("Decoding cinematic DNA..."):
                names, posters = recommend(closest)
            
            if names:
                cols = st.columns(5, gap="medium")
                for i, (title, poster) in enumerate(zip(names, posters)):
                    with cols[i]:
                        render_movie_card(title, poster, i)
            else:
                st.error("The archive is silent on this matter.")

st.markdown("<div style='height: 5rem'></div>", unsafe_allow_html=True)
render_footer()
