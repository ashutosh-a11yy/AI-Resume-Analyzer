import streamlit as st
import plotly.graph_objects as go
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from backend.recommendation.skill_gap_analyzer import SkillGapAnalyzer

st.set_page_config(page_title="Skill Gap", page_icon="📈", layout="wide")
if not st.session_state.get('authenticated'): st.error("Please login first."); st.stop()

analyzer = SkillGapAnalyzer()
st.title("📈 Skill Gap Analysis")
st.markdown("---")

parsed_data = st.session_state.get('parsed_data')
if not parsed_data: st.warning("Please upload a resume first."); st.stop()

if isinstance(parsed_data.get('skills'), str):
    try: parsed_data['skills'] = eval(parsed_data['skills'])
    except: parsed_data['skills'] = []

career_options = list(analyzer.career_skills.keys())
selected_career = st.selectbox("🎯 Select Target Career", career_options)

if st.button("📊 Analyze Skill Gap", use_container_width=True):
    with st.spinner("Analyzing..."):
        result = analyzer.analyze_gap(parsed_data.get('skills', []), selected_career)
        st.session_state['skill_gap_result'] = result

result = st.session_state.get('skill_gap_result')
if result and 'error' not in result:
    st.metric("🎯 Career Readiness", f"{result['match_percentage']}%")
    st.subheader(result['readiness_level'])
    st.info(f"⏱️ Estimated learning time: **{result['estimated_learning_time']}**")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("✅ Skills You Have")
        for s in result['matching_skills']: st.success(f"✅ {s}")
    with col2:
        st.subheader("❌ Skills to Learn")
        for s in result['missing_skills'][:8]: st.error(f"❌ {s}")

    st.subheader("🗺️ Learning Roadmap")
    for step in result.get('roadmap', []):
        st.write(f"**Step {step['step']} ({step['priority']} Priority):** {step['skill']} — {step['duration']}")

    st.subheader("📚 Learning Resources")
    for skill, resources in result.get('learning_resources', {}).items():
        with st.expander(f"📖 {skill}"):
            for r in resources: st.write(f"• {r}")