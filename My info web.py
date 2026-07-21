import streamlit as st
import sqlite3
import os
from datetime import datetime
import base64
from pathlib import Path

# ==========================================
# PAGE CONFIG — MUST BE FIRST
# ==========================================

st.set_page_config(
    page_title="Lakshman Kanaparthi | Portfolio",
    page_icon="🚀",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==========================================
# DATABASE + DATA INSERTION
# ==========================================

DB_PATH = "lakshman_portfolio.db"

def init_and_seed_db():
    """Create DB and insert Lakshman's data automatically"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # Create table
    c.execute("""
        CREATE TABLE IF NOT EXISTS profile (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT, email TEXT, phone TEXT, bio TEXT, skills TEXT,
            github TEXT, linkedin TEXT,
            project1_name TEXT, project1_desc TEXT, project1_link TEXT,
            project2_name TEXT, project2_desc TEXT, project2_link TEXT,
            project3_name TEXT, project3_desc TEXT, project3_link TEXT,
            created_at TEXT
        )
    """)
    
    # Check if data already exists
    c.execute("SELECT COUNT(*) FROM profile")
    count = c.fetchone()[0]
    
    # Insert Lakshman's data only if DB is empty
    if count == 0:
        c.execute("""
            INSERT INTO profile (
                name, email, phone, bio, skills,
                github, linkedin,
                project1_name, project1_desc, project1_link,
                project2_name, project2_desc, project2_link,
                project3_name, project3_desc, project3_link,
                created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            "Lakshman Kanaparthi",           # name
            "laxmankanaparthi09@gmail.com",   # email
            "",                               # phone (not provided)
            "Computer Science Engineering student with a passion for technology, "
            "data analytics, and problem-solving. Enthusiastic about building "
            "efficient solutions and continuously learning new technologies.",  # bio
            "Python, SQL, Excel, Data Analytics, Data Visualization, AWS, "
            "Linux, Networking, Problem Solving, Teamwork",  # skills
            "https://github.com/LakshmanKanaparthi",   # github
            "https://www.linkedin.com/in/lakshman-kanaparthi12",  # linkedin
            "", "", "",   # project1 (none)
            "", "", "",   # project2 (none)
            "", "", "",   # project3 (none)
            datetime.now().strftime("%B %Y")   # created_at
        ))
        conn.commit()
    
    conn.close()

# Initialize DB with data
init_and_seed_db()

def get_profile():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM profile ORDER BY id DESC LIMIT 1")
    row = c.fetchone()
    conn.close()
    return dict(row) if row else None


# ==========================================
# CUSTOM STYLING (All in Python string)
# ==========================================

st.markdown("""
<style>
    /* ===== GLOBAL ===== */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
    
    * { font-family: 'Inter', -apple-system, sans-serif; }
    .stApp { background: #f8fafc; }
    
    /* ===== HEADER CARD ===== */
    .header-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        padding: 50px 40px;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 20px 60px rgba(0,0,0,0.3);
    }
    .header-card h1 {
        color: #ffffff;
        font-size: 2.8em;
        font-weight: 800;
        margin: 0 0 5px 0;
        letter-spacing: -0.5px;
    }
    .header-card .title-badge {
        display: inline-block;
        background: rgba(255,255,255,0.15);
        color: #64ffda;
        padding: 8px 24px;
        border-radius: 50px;
        font-size: 1em;
        font-weight: 600;
        margin: 10px 0;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(100,255,218,0.3);
    }
    .header-card .tagline {
        color: #8892b0;
        font-size: 1em;
        margin-top: 10px;
    }
    
    /* ===== AVATAR ===== */
    .avatar-circle {
        width: 120px;
        height: 120px;
        border-radius: 50%;
        background: linear-gradient(135deg, #64ffda, #0ea5e9);
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto 20px auto;
        font-size: 3em;
        font-weight: 800;
        color: #0a192f;
        border: 4px solid rgba(100,255,218,0.5);
        box-shadow: 0 10px 30px rgba(100,255,218,0.2);
    }
    
    /* ===== SECTION TITLES ===== */
    .section-title {
        display: flex;
        align-items: center;
        gap: 10px;
        font-size: 1.4em;
        font-weight: 700;
        color: #1a1a2e;
        margin: 30px 0 20px 0;
        padding-bottom: 10px;
        border-bottom: 3px solid #0ea5e9;
    }
    .section-title .icon { font-size: 1.2em; }
    
    /* ===== INFO CARDS ===== */
    .info-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 15px;
    }
    .info-card {
        background: white;
        padding: 18px 22px;
        border-radius: 12px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.06);
        border: 1px solid #eef2f6;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .info-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
    }
    .info-card .label {
        font-size: 0.75em;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #64748b;
        font-weight: 600;
    }
    .info-card .value {
        font-size: 1em;
        color: #1a1a2e;
        font-weight: 500;
        margin-top: 4px;
        word-break: break-word;
    }
    .info-card .value a {
        color: #0ea5e9;
        text-decoration: none;
    }
    .info-card .value a:hover { text-decoration: underline; }
    
    /* ===== SKILL BADGES ===== */
    .skill-container {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        margin-top: 5px;
    }
    .skill-badge {
        background: linear-gradient(135deg, #e0f2fe, #dbeafe);
        color: #0369a1;
        padding: 8px 18px;
        border-radius: 50px;
        font-size: 0.85em;
        font-weight: 600;
        border: 1px solid #bae6fd;
        transition: all 0.2s;
    }
    .skill-badge:hover {
        background: linear-gradient(135deg, #0ea5e9, #0284c7);
        color: white;
        border-color: #0ea5e9;
        transform: scale(1.05);
    }
    
    /* ===== SOCIAL BUTTONS ===== */
    .social-row {
        display: flex;
        gap: 15px;
        justify-content: center;
        margin-top: 20px;
    }
    .social-btn {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 12px 28px;
        border-radius: 50px;
        font-weight: 600;
        font-size: 0.95em;
        text-decoration: none;
        transition: all 0.3s;
        border: none;
        cursor: pointer;
    }
    .social-btn.github {
        background: #1a1a2e;
        color: white;
    }
    .social-btn.github:hover {
        background: #000;
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(26,26,46,0.3);
    }
    .social-btn.linkedin {
        background: #0a66c2;
        color: white;
    }
    .social-btn.linkedin:hover {
        background: #004182;
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(10,102,194,0.3);
    }
    .social-btn.email {
        background: #ea4335;
        color: white;
    }
    .social-btn.email:hover {
        background: #c5221f;
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(234,67,53,0.3);
    }
    
    /* ===== BIO SECTION ===== */
    .bio-box {
        background: white;
        padding: 25px 30px;
        border-radius: 14px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.06);
        border-left: 5px solid #0ea5e9;
        margin: 10px 0 20px 0;
        line-height: 1.7;
        color: #334155;
        font-size: 1.05em;
    }
    
    /* ===== FOOTER ===== */
    .footer {
        text-align: center;
        padding: 30px 0 10px 0;
        color: #94a3b8;
        font-size: 0.85em;
        border-top: 1px solid #e2e8f0;
        margin-top: 40px;
    }
    
    /* ===== RESPONSIVE ===== */
    @media (max-width: 640px) {
        .info-grid { grid-template-columns: 1fr; }
        .header-card h1 { font-size: 2em; }
        .social-row { flex-direction: column; align-items: center; }
        .header-card { padding: 30px 20px; }
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display: none;}
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: white;
        padding: 8px;
        border-radius: 14px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.06);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 10px 24px;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #0ea5e9, #0284c7) !important;
        color: white !important;
    }
    
    /* Status indicators */
    .status-dot {
        display: inline-block;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        margin-right: 8px;
    }
    .status-dot.green { background: #22c55e; }
</style>
""", unsafe_allow_html=True)


# ==========================================
# FETCH LAKSHMAN'S DATA
# ==========================================

profile = get_profile()

# ==========================================
# HERO / HEADER SECTION
# ==========================================

# Avatar with initials
initials = "LK"
if profile and profile["name"]:
    parts = profile["name"].split()
    if len(parts) >= 2:
        initials = parts[0][0] + parts[1][0]

st.markdown(f"""
<div class="header-card">
    <div class="avatar-circle">{initials}</div>
    <h1>{profile['name'] if profile else 'Lakshman Kanaparthi'}</h1>
    <div class="title-badge">🎓 Computer Science Engineering Student</div>
    <p class="tagline">🚀 Data Analytics • Python • AWS • Problem Solver</p>
    <div class="social-row">
        <a href="{profile['github']}" target="_blank" class="social-btn github">
            🐙 GitHub
        </a>
        <a href="{profile['linkedin']}" target="_blank" class="social-btn linkedin">
            💼 LinkedIn
        </a>
        <a href="mailto:{profile['email']}" class="social-btn email">
            📧 Email
        </a>
    </div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# MAIN CONTENT — TABS
# ==========================================

tab1, tab2, tab3 = st.tabs(["📋 About Me", "🛠 Skills", "📬 Contact"])

# ----- TAB 1: About Me -----
with tab1:
    # Bio
    st.markdown('<div class="section-title"><span class="icon">👤</span> About Me</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="bio-box">{profile["bio"]}</div>', unsafe_allow_html=True)
    
    # Quick Info Grid
    st.markdown('<div class="section-title"><span class="icon">📋</span> Quick Info</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        <div class="info-card">
            <div class="label">Full Name</div>
            <div class="value">{profile['name']}</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="info-card">
            <div class="label">Email</div>
            <div class="value"><a href="mailto:{profile['email']}">{profile['email']}</a></div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="info-card">
            <div class="label">Education</div>
            <div class="value">B.Tech — Computer Science Engineering</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="info-card">
            <div class="label">Status</div>
            <div class="value"><span class="status-dot green"></span> Active — Open to Opportunities</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Stats / Highlights
    st.markdown('<div class="section-title"><span class="icon">📊</span> Highlights</div>', unsafe_allow_html=True)
    
    mcol1, mcol2, mcol3, mcol4 = st.columns(4)
    metrics = [
        ("🐍", "Python", "Primary Language"),
        ("📊", "Data Analytics", "Core Skill"),
        ("☁️", "AWS", "Cloud Platform"),
        ("🔧", "Problem Solving", "Strong Suit")
    ]
    
    for col, (icon, title, subtitle) in zip([mcol1, mcol2, mcol3, mcol4], metrics):
        with col:
            st.markdown(f"""
            <div style="background:white;padding:20px;border-radius:12px;text-align:center;
                        box-shadow:0 2px 10px rgba(0,0,0,0.06);border:1px solid #eef2f6;">
                <div style="font-size:2em;margin-bottom:5px;">{icon}</div>
                <div style="font-weight:700;color:#1a1a2e;">{title}</div>
                <div style="font-size:0.75em;color:#64748b;">{subtitle}</div>
            </div>
            """, unsafe_allow_html=True)


# ----- TAB 2: Skills -----
with tab2:
    st.markdown('<div class="section-title"><span class="icon">🛠</span> Technical Skills</div>', unsafe_allow_html=True)
    
    if profile and profile["skills"]:
        skills = [s.strip() for s in profile["skills"].split(",")]
        
        # Categorize skills
        categories = {
            "💻 Programming": ["Python"],
            "🗄️ Databases": ["SQL"],
            "📊 Data & Analytics": ["Excel", "Data Analytics", "Data Visualization"],
            "☁️ Cloud & DevOps": ["AWS", "Linux"],
            "🔗 Networking": ["Networking"],
            "🧠 Professional": ["Problem Solving", "Teamwork"]
        }
        
        for category, cat_skills in categories.items():
            with st.expander(category, expanded=True):
                # Show only skills that actually exist in the list
                existing = [s for s in cat_skills if s in skills]
                if existing:
                    badges = "".join([f'<span class="skill-badge">{s}</span>' for s in existing])
                    st.markdown(f'<div class="skill-container">{badges}</div>', unsafe_allow_html=True)
                else:
                    st.caption("No skills in this category")
        
        # Show all skills in a row
        st.markdown('<div class="section-title" style="margin-top:30px;"><span class="icon">🏆</span> All Skills</div>', unsafe_allow_html=True)
        all_badges = "".join([f'<span class="skill-badge">{s}</span>' for s in skills])
        st.markdown(f'<div class="skill-container">{all_badges}</div>', unsafe_allow_html=True)
    
    # Interest / Learning
    st.markdown('<div class="section-title" style="margin-top:30px;"><span class="icon">📚</span> Currently Learning</div>', unsafe_allow_html=True)
    interests = ["Machine Learning", "Deep Learning", "Cloud Architecture", "Big Data"]
    interest_badges = "".join([f'<span class="skill-badge" style="background:linear-gradient(135deg,#fef3c7,#fde68a);color:#92400e;border-color:#fcd34d;">{s}</span>' for s in interests])
    st.markdown(f'<div class="skill-container">{interest_badges}</div>', unsafe_allow_html=True)


# ----- TAB 3: Contact -----
with tab3:
    st.markdown('<div class="section-title"><span class="icon">📬</span> Get In Touch</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="bio-box" style="text-align:center;border-left-color:#22c55e;">
        <p style="font-size:1.1em;margin-bottom:15px;">
            I'm always open to new opportunities, collaborations, and interesting projects!
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-title"><span class="icon">📞</span> Contact Details</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        <div class="info-card">
            <div class="label">📧 Email</div>
            <div class="value"><a href="mailto:{profile['email']}">{profile['email']}</a></div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="info-card">
            <div class="label">🐙 GitHub</div>
            <div class="value"><a href="{profile['github']}" target="_blank">{profile['github']}</a></div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="info-card">
            <div class="label">💼 LinkedIn</div>
            <div class="value"><a href="{profile['linkedin']}" target="_blank">{profile['linkedin']}</a></div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="info-card">
            <div class="label">📍 Location</div>
            <div class="value">India 🌏</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Direct contact buttons
    st.markdown('<div style="text-align:center;margin-top:25px;">', unsafe_allow_html=True)
    bcol1, bcol2, bcol3 = st.columns(3)
    with bcol1:
        st.link_button("📧 Send Email", f"mailto:{profile['email']}", use_container_width=True)
    with bcol2:
        st.link_button("🐙 View GitHub", profile['github'], use_container_width=True)
    with bcol3:
        st.link_button("💼 View LinkedIn", profile['linkedin'], use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ==========================================
# FOOTER
# ==========================================

st.markdown(f"""
<div class="footer">
    <p>🚀 Built with <strong>Python</strong> • Streamlit + SQLite</p>
    <p>© {datetime.now().year} {profile['name'] if profile else 'Lakshman Kanaparthi'} • All Rights Reserved</p>
</div>
""", unsafe_allow_html=True)