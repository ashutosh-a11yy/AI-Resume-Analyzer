import streamlit as st
import plotly.express as px
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from backend.recommendation.career_recommender import CareerRecommender

st.set_page_config(page_title="Career Paths", page_icon="🚀", layout="wide")
if not st.session_state.get('authenticated'): st.error("Please login first."); st.stop()

recommender = CareerRecommender()
st.title("🚀 Career Recommendations")
st.markdown("---")

parsed_data = st.session_state.get('parsed_data')
if not parsed_data: st.warning("Please upload a resume first."); st.stop()

if isinstance(parsed_data.get('skills'), str):
    try: parsed_data['skills'] = eval(parsed_data['skills'])
    except: parsed_data['skills'] = []

if st.button("🔍 Get Career Recommendations", use_container_width=True):
    with st.spinner("Analyzing your profile..."):
        recommendations = recommender.recommend_careers(
            parsed_data.get('skills', []),
            parsed_data.get('experience', [])
        )
        st.session_state['career_recommendations'] = recommendations

recommendations = st.session_state.get('career_recommendations', [])
if recommendations:
    # Bar chart
    careers = [r['career'] for r in recommendations]
    scores = [r['score'] for r in recommendations]
    fig = px.bar(x=scores, y=careers, orientation='h',
                 title="Career Match Scores",
                 color=scores, color_continuous_scale='Viridis',
                 template='plotly_dark')
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)

    for rec in recommendations:
        with st.expander(f"**{rec['career']}** — {rec['score']}% match"):
            col1, col2, col3 = st.columns(3)
            col1.metric("Match", f"{rec['score']}%")
            col2.metric("Salary", rec['salary'])
            col3.metric("Growth", rec['growth_rate'])
            st.write(f"📝 {rec['description']}")
            col1, col2 = st.columns(2)
            with col1:
                st.write("✅ **You have:**")
                for s in rec['matching_skills'][:5]: st.write(f"• {s}")
            with col2:
                st.write("❌ **You need:**")
                for s in rec['missing_skills'][:5]: st.write(f"• {s}")