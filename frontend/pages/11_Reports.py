import streamlit as st
import plotly.express as px
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from backend.utils.database import Database
from backend.utils.helpers import format_datetime, safe_eval_list

st.set_page_config(page_title="Reports", page_icon="📋", layout="wide")
if not st.session_state.get('authenticated'): st.error("Please login first."); st.stop()

db = Database()
st.title("📋 Analysis Reports")
st.markdown("---")

user_id = st.session_state.user['id']
reports = db.get_analysis_reports(user_id)

if not reports:
    st.info("No reports yet. Analyze a resume to generate reports.")
    st.stop()

st.metric("Total Reports", len(reports))

scores = [r['ats_score'] for r in reports if r.get('ats_score')]
if scores:
    fig = px.histogram(x=scores, nbins=10, title="Score Distribution",
                       color_discrete_sequence=['#6c63ff'], template='plotly_dark')
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)

st.subheader("📄 All Reports")
for r in reports:
    with st.expander(f"Report #{r['id']} — Score: {r['ats_score']}% — {r.get('created_at','')[:10]}"):
        col1, col2, col3 = st.columns(3)
        col1.metric("ATS Score", f"{r['ats_score']}%")
        col2.metric("Grade", r.get('ats_grade', 'N/A'))
        col3.metric("Job Match", f"{r.get('job_match_score') or 0}%")

        missing = safe_eval_list(str(r.get('missing_sections', '[]')))
        if missing:
            st.write("**Missing Sections:**", ", ".join(missing))
        suggestions = safe_eval_list(str(r.get('suggestions', '[]')))
        if suggestions:
            st.write("**Top Suggestion:**", suggestions[0] if suggestions else '')