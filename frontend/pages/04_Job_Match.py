import streamlit as st
import plotly.express as px
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from backend.recommendation.job_matcher import JobMatcher
from backend.utils.database import Database

st.set_page_config(page_title="Job Match", page_icon="💼", layout="wide")
if not st.session_state.get('authenticated'): st.error("Please login first."); st.stop()

matcher = JobMatcher()
db = Database()

st.title("💼 Job Description Matcher")
st.markdown("---")

parsed_data = st.session_state.get('parsed_data')
if not parsed_data:
    st.warning("Please upload a resume first."); st.stop()

col1, col2 = st.columns(2)
with col1:
    job_title = st.text_input("Job Title", placeholder="e.g. Senior Python Developer")
    company = st.text_input("Company Name", placeholder="e.g. Google")
with col2:
    job_desc = st.text_area("Paste Job Description", height=200)

if st.button("🔍 Match Resume to Job", use_container_width=True) and job_desc:
    with st.spinner("Analyzing match..."):
        if isinstance(parsed_data.get('skills'), str):
            try: parsed_data['skills'] = eval(parsed_data['skills'])
            except: parsed_data['skills'] = []
        result = matcher.match_resume_to_job(parsed_data, job_desc, job_title)
        st.session_state['job_match_result'] = result

        if st.session_state.get('current_resume_id'):
            db.save_job_description(st.session_state.user['id'],
                job_title or 'Unknown', company or 'Unknown', job_desc)

result = st.session_state.get('job_match_result')
if result:
    st.markdown("---")
    c1, c2, c3 = st.columns(3)
    c1.metric("🎯 Overall Match", f"{result['overall_match_score']}%")
    c2.metric("🛠️ Skill Match", f"{result['skill_match_score']}%")
    c3.metric("📝 Text Similarity", f"{result['text_similarity_score']}%")

    st.subheader(result['match_grade'])

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("✅ Matching Skills")
        for s in result['matching_skills'][:10]:
            st.success(f"✅ {s}")
    with col2:
        st.subheader("❌ Missing Skills")
        for s in result['missing_skills'][:10]:
            st.error(f"❌ {s}")

    st.subheader("💡 Improvement Tips")
    for tip in result['improvement_tips']:
        st.info(f"💡 {tip}")