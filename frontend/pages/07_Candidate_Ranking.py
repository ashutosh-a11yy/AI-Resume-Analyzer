import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from backend.recommendation.job_matcher import JobMatcher
from backend.utils.database import Database

st.set_page_config(page_title="Candidate Ranking", page_icon="🏆", layout="wide")
if not st.session_state.get('authenticated'): st.error("Please login first."); st.stop()

db = Database()
matcher = JobMatcher()
st.title("🏆 Candidate Ranking")
st.markdown("---")

job_desc = st.text_area("Paste Job Description to rank all candidates", height=150)

if st.button("🏆 Rank All Candidates", use_container_width=True) and job_desc:
    with st.spinner("Ranking candidates..."):
        resumes = db.get_user_resumes(st.session_state.user['id'])
        candidates = []
        for resume in resumes:
            parsed = db.get_parsed_data(resume['id'])
            if parsed:
                if isinstance(parsed.get('skills'), str):
                    try: parsed['skills'] = eval(parsed['skills'])
                    except: parsed['skills'] = []
                parsed['raw_text'] = parsed.get('summary', '') + ' ' + str(parsed.get('skills', ''))
                candidates.append({'id': resume['id'], 'name': parsed.get('name', f"Resume #{resume['id']}"), 'parsed_data': parsed})

        if candidates:
            ranked = matcher.rank_candidates(job_desc, candidates)
            st.subheader(f"📊 Rankings ({len(ranked)} candidates)")
            for r in ranked:
                medal = ['🥇','🥈','🥉'][r['rank']-1] if r['rank'] <= 3 else f"#{r['rank']}"
                with st.expander(f"{medal} {r['candidate_name']} — {r['match_score']}%"):
                    c1, c2 = st.columns(2)
                    c1.metric("Match Score", f"{r['match_score']}%")
                    c2.metric("Skill Match", f"{r['skill_match']}%")
                    st.write("**Matching Skills:**", ", ".join(r['matching_skills'][:8]))
        else:
            st.warning("No resumes found to rank.")