import streamlit as st
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.utils.database import Database
from backend.auth.authentication import Authentication

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS
# CSS
st.markdown("""
<style>

/* Hide Streamlit Branding */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Main Background */
.stApp{
    background:
    radial-gradient(circle at 20% 20%, rgba(120,119,198,0.4), transparent 30%),
    radial-gradient(circle at 80% 30%, rgba(255,0,128,0.25), transparent 30%),
    radial-gradient(circle at 50% 80%, rgba(0,255,255,0.2), transparent 30%),
    linear-gradient(135deg,#050816,#0b1120,#111827);
    background-attachment: fixed;
}

/* Glass Effect Sidebar */
[data-testid="stSidebar"]{
    background: rgba(17,24,39,0.7);
    backdrop-filter: blur(25px);
    border-right: 1px solid rgba(255,255,255,0.1);
}

/* Neon Title */
.main-header{
    font-size:4rem;
    font-weight:900;
    text-align:center;
    color:#ffffff;
    text-shadow:
    0 0 10px #00ffff,
    0 0 20px #00ffff,
    0 0 40px #00ffff;
}

/* Hero Card */
.hero{
    background: rgba(255,255,255,0.06);
    backdrop-filter: blur(25px);
    border:1px solid rgba(255,255,255,0.15);
    border-radius:25px;
    padding:40px;
    text-align:center;
    margin-bottom:25px;
    box-shadow:
    0 0 25px rgba(0,255,255,0.2),
    0 0 50px rgba(108,99,255,0.2);
}

/* Metrics */
div[data-testid="metric-container"]{
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(20px);
    border-radius:20px;
    padding:20px;
    border:1px solid rgba(255,255,255,0.1);
    box-shadow:0 0 20px rgba(0,255,255,0.15);
    transition:0.4s;
}

div[data-testid="metric-container"]:hover{
    transform:translateY(-8px);
    box-shadow:0 0 30px rgba(0,255,255,0.4);
}

/* Buttons */
.stButton>button{
    width:100%;
    border:none;
    border-radius:15px;
    color:white;
    font-weight:bold;
    background:linear-gradient(135deg,#00c6ff,#6c63ff,#ff00ff);
    background-size:300% 300%;
    animation:glow 6s ease infinite;
}

@keyframes glow{
    0%{background-position:0% 50%;}
    50%{background-position:100% 50%;}
    100%{background-position:0% 50%;}
}

.stButton>button:hover{
    transform:scale(1.04);
    box-shadow:0 0 30px #00ffff;
}

/* Inputs */
.stTextInput input,
.stTextArea textarea{
    background:rgba(255,255,255,0.06)!important;
    border-radius:12px!important;
    color:white!important;
    border:1px solid rgba(255,255,255,0.15)!important;
}

/* Tabs */
.stTabs [data-baseweb="tab"]{
    background:rgba(255,255,255,0.05);
    border-radius:10px;
}

h1,h2,h3,h4,h5{
    color:white!important;
}

</style>
""", unsafe_allow_html=True)
# Session state init
for key in ['authenticated', 'user', 'token']:
    if key not in st.session_state:
        st.session_state[key] = False if key == 'authenticated' else None

auth = Authentication()
db = Database()

def login_page():

    st.markdown("""
    <div class="hero">
        <h1 class="main-header">🤖 AI Resume Analyzer</h1>
        <h3>ATS Score • Job Match • Career Intelligence</h3>
        <p>Upload Resume → Analyze → Improve → Get Hired</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])

    with tab1:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login", use_container_width=True)
            if submitted:
                result = auth.login(username, password)
                if result['success']:
                    st.session_state.authenticated = True
                    st.session_state.user = result['user']
                    st.session_state.token = result['token']
                    st.success("✅ Login successful!")
                    st.rerun()
                else:
                    st.error(f"❌ {result['error']}")

    with tab2:
        with st.form("register_form"):
            new_username = st.text_input("Username")
            new_email = st.text_input("Email")
            new_password = st.text_input("Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")
            submitted = st.form_submit_button("Register", use_container_width=True)
            if submitted:
                if new_password != confirm_password:
                    st.error("❌ Passwords do not match")
                else:
                    result = auth.register(new_username, new_email, new_password)
                    if result['success']:
                        st.success("✅ Registered! Please login.")
                    else:
                        st.error(f"❌ {result['error']}")

def sidebar():
    with st.sidebar:
        st.markdown("## 🎯 AI Resume Analyzer")
        user = st.session_state.user
        st.markdown(f"**👤 {user['username']}** `{user['role'].upper()}`")
        st.divider()
        st.markdown("### 📁 Navigation")
        st.page_link("pages/01_Dashboard.py", label="📊 Dashboard")
        st.page_link("pages/02_Resume_Upload.py", label="📤 Upload Resume")
        st.page_link("pages/03_ATS_Analysis.py", label="🎯 ATS Analysis")
        st.page_link("pages/04_Job_Match.py", label="💼 Job Match")
        st.page_link("pages/05_Skill_Gap.py", label="📈 Skill Gap")
        st.page_link("pages/06_Career_Recommendations.py", label="🚀 Career Paths")
        st.page_link("pages/07_Candidate_Ranking.py", label="🏆 Ranking")
        st.page_link("pages/08_Interview_Questions.py", label="💬 Interview Prep")
        st.page_link("pages/11_Reports.py", label="📋 Reports")
        if user.get('role') == 'admin':
            st.page_link("pages/12_Admin_Panel.py", label="⚙️ Admin Panel")
        st.divider()
        if st.button("🚪 Logout", use_container_width=True):
            auth.logout(st.session_state.token)
            for key in ['authenticated', 'user', 'token']:
                st.session_state[key] = False if key == 'authenticated' else None
            st.rerun()

def main():
    db.initialize_database()
    if not st.session_state.authenticated:
        login_page()
    else:
        sidebar()
        st.markdown('<div class="main-header">🎯 Welcome to AI Resume Analyzer</div>', unsafe_allow_html=True)
        stats = db.get_statistics(st.session_state.user['id'])
        c1, c2, c3 = st.columns(3)
        with c1:
            st.metric("📄 Total Resumes", stats['total_resumes'])
        with c2:
            st.metric("📊 Total Analyses", stats['total_analyses'])
        with c3:
            st.metric("⭐ Avg ATS Score", f"{stats['average_score']}%")

main()