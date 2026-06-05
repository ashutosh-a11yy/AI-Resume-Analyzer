import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from backend.utils.database import Database
from backend.reporting.analytics import Analytics

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

if not st.session_state.get('authenticated'):
    st.error("Please login first."); st.stop()

db = Database()
analytics = Analytics()
user_id = st.session_state.user['id']

st.title("📊 Dashboard")
st.markdown("---")

stats = db.get_statistics(user_id)
user_analytics = analytics.get_user_analytics(user_id)

c1, c2, c3, c4 = st.columns(4)
c1.metric("📄 Resumes", stats['total_resumes'])
c2.metric("🎯 Analyses", stats['total_analyses'])
c3.metric("⭐ Avg Score", f"{stats['average_score']}%")
c4.metric("📈 Best Score", f"{user_analytics.get('best_score', 0)}%")

reports = db.get_analysis_reports(user_id)
if reports:
    scores = [r['ats_score'] for r in reports if r.get('ats_score')]
    if scores:
        fig = go.Figure()
        fig.add_trace(go.Scatter(y=scores, mode='lines+markers',
            line=dict(color='#6c63ff', width=3),
            marker=dict(size=8, color='#a855f7')))
        fig.update_layout(title="ATS Score Trend", template='plotly_dark',
                          paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Recent Analyses")
    for r in reports[:5]:
        col1, col2, col3 = st.columns([3,1,1])
        with col1: st.write(f"📄 Resume #{r['resume_id']}")
        with col2: st.metric("Score", f"{r['ats_score']}%")
        with col3: st.write(r.get('ats_grade', 'N/A'))
else:
    st.info("📤 Upload and analyze your first resume to see dashboard stats!")