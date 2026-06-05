import streamlit as st
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from backend.utils.database import Database

st.set_page_config(page_title="Interview Prep", page_icon="💬", layout="wide")
if not st.session_state.get('authenticated'): st.error("Please login first."); st.stop()

db = Database()
st.title("💬 Interview Question Generator")
st.markdown("---")

parsed_data = st.session_state.get('parsed_data')
if not parsed_data: st.warning("Please upload a resume first."); st.stop()

if isinstance(parsed_data.get('skills'), str):
    try: parsed_data['skills'] = eval(parsed_data['skills'])
    except: parsed_data['skills'] = []

skills = parsed_data.get('skills', [])
experience = parsed_data.get('experience', [])

difficulty = st.selectbox("Difficulty Level", ["Easy", "Medium", "Hard", "Mixed"])
num_questions = st.slider("Number of Questions", 5, 25, 10)

def generate_questions(skills, experience, difficulty, num):
    questions = []

    # Technical questions
    for skill in skills[:5]:
        questions.append({
            'type': 'Technical',
            'question': f"Explain your experience with {skill} and provide a real-world example.",
            'difficulty': 'Medium'
        })
        questions.append({
            'type': 'Technical',
            'question': f"What are the best practices you follow when using {skill}?",
            'difficulty': 'Hard'
        })

    # Behavioral
    behavioral = [
        "Tell me about a challenging project and how you overcame obstacles.",
        "Describe a situation where you had to learn a new technology quickly.",
        "How do you handle tight deadlines and competing priorities?",
        "Tell me about a time you disagreed with a team member. How did you resolve it?",
        "Describe your most impactful project and the results achieved.",
    ]
    for q in behavioral:
        questions.append({'type': 'Behavioral', 'question': q, 'difficulty': 'Medium'})

    # Situational
    situational = [
        "How would you approach debugging a production issue with no logs?",
        "If you joined a new team, how would you get up to speed quickly?",
        "How would you prioritize tasks when everything is marked urgent?",
    ]
    for q in situational:
        questions.append({'type': 'Situational', 'question': q, 'difficulty': 'Hard'})

    return questions[:num]

if st.button("🎯 Generate Interview Questions", use_container_width=True):
    questions = generate_questions(skills, experience, difficulty, num_questions)
    st.session_state['interview_questions'] = questions

questions = st.session_state.get('interview_questions', [])
if questions:
    for i, q in enumerate(questions, 1):
        qtype = q['type']
        icon = '🔧' if qtype == 'Technical' else ('🧠' if qtype == 'Behavioral' else '💡')
        with st.expander(f"{icon} Q{i}: {q['question'][:60]}..."):
            st.write(f"**Question:** {q['question']}")
            st.write(f"**Type:** `{qtype}` | **Difficulty:** `{q['difficulty']}`")
            st.text_area(f"Your Answer (Q{i})", placeholder="Type your answer here...", key=f"ans_{i}")