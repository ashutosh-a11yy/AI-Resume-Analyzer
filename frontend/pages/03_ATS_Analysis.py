import streamlit as st
import plotly.graph_objects as go
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from backend.ats.ats_engine import ATSEngine
from backend.utils.database import Database

st.set_page_config(page_title="ATS Analysis", page_icon="🎯", layout="wide")
if not st.session_state.get('authenticated'): st.error("Please login first."); st.stop()

db = Database()
engine = ATSEngine()

st.title("🎯 ATS Score Analysis")
st.markdown("---")

resume_id = st.session_state.get('current_resume_id')
parsed_data = st.session_state.get('parsed_data')

if not resume_id or not parsed_data:
    st.warning("⚠️ Please upload a resume first from the **Upload Resume** page.")
    st.stop()

if st.button("🔍 Run ATS Analysis", use_container_width=True):
    with st.spinner("Analyzing resume..."):
        if isinstance(parsed_data.get('skills'), str):
            try: parsed_data['skills'] = eval(parsed_data['skills'])
            except: parsed_data['skills'] = []
        report = engine.analyze_resume(parsed_data)
        st.session_state['ats_report'] = report

        db.save_analysis_report(resume_id, st.session_state.user['id'], {
            'ats_score': report['ats_score'],
            'ats_grade': report['ats_grade'],
            'completeness_score': report.get('resume_completeness', 0),
            'overall_score': report['ats_score'],
            'missing_sections': report.get('missing_sections', []),
            'suggestions': report.get('improvement_suggestions', []),
        })

report = st.session_state.get('ats_report')
if report:
    score = report['ats_score']
    grade = report['ats_grade']

    col1, col2, col3 = st.columns(3)
    col1.metric("🎯 ATS Score", f"{score}%")
    col2.metric("📊 Grade", grade)
    col3.metric("✅ Completeness", f"{report.get('resume_completeness', 0)}%")

    # Radar chart
    breakdown = report.get('score_breakdown', {})
    categories = [k.replace('_', ' ').title() for k in breakdown if k != 'overall']
    values = [breakdown[k] for k in breakdown if k != 'overall']
    if categories:
        fig = go.Figure(data=go.Scatterpolar(r=values, theta=categories, fill='toself',
                        line_color='#6c63ff'))
        fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0,100])),
                          title="Score Breakdown", template='plotly_dark',
                          paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("⚠️ Missing Sections")
        missing = report.get('missing_sections', [])
        if missing:
            for m in missing: st.error(f"❌ {m}")
        else:
            st.success("✅ All sections present!")

    with col2:
        st.subheader("💡 Suggestions")
        for s in report.get('improvement_suggestions', [])[:6]:
            st.info(f"💡 {s}")