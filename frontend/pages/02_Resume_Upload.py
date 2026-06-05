import streamlit as st
import os, sys, uuid
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from backend.utils.database import Database
from backend.parsers.resume_parser import ResumeParser
from config.settings import Settings

st.set_page_config(page_title="Upload Resume", page_icon="📤", layout="wide")
if not st.session_state.get('authenticated'): st.error("Please login first."); st.stop()

db = Database()
parser = ResumeParser()
Settings.ensure_dirs()

st.title("📤 Upload Resume")
st.markdown("---")

uploaded_file = st.file_uploader("Choose a resume file", type=['pdf', 'docx'],
                                  help="Max size: 10MB")

if uploaded_file:
    st.success(f"✅ File selected: **{uploaded_file.name}** ({uploaded_file.size/1024:.1f} KB)")
    col1, col2 = st.columns(2)
    with col1:
        st.info(f"📎 Type: {uploaded_file.type}")
    with col2:
        st.info(f"📦 Size: {uploaded_file.size/1024:.1f} KB")

    if st.button("🚀 Upload & Parse Resume", use_container_width=True):
        with st.spinner("Uploading and parsing..."):
            ext = os.path.splitext(uploaded_file.name)[1].lower()
            unique_name = f"{uuid.uuid4().hex}{ext}"
            file_path = os.path.join(Settings.RESUMES_DIR, unique_name)

            with open(file_path, 'wb') as f:
                f.write(uploaded_file.read())

            file_type = 'pdf' if ext == '.pdf' else 'docx'
            resume_id = db.upload_resume(
                st.session_state.user['id'],
                unique_name, uploaded_file.name,
                file_path, file_type, uploaded_file.size
            )

            parsed_data = parser.parse_resume(file_path, file_type)
            db.save_parsed_data(resume_id, parsed_data)

            st.session_state['current_resume_id'] = resume_id
            st.session_state['parsed_data'] = parsed_data
            st.success(f"✅ Resume uploaded! ID: #{resume_id}")

        st.subheader("📋 Parsed Information")
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Name:** {parsed_data.get('name', 'N/A')}")
            st.write(f"**Email:** {parsed_data.get('email', 'N/A')}")
            st.write(f"**Phone:** {parsed_data.get('phone', 'N/A')}")
            st.write(f"**LinkedIn:** {parsed_data.get('linkedin_url', 'N/A')}")
        with col2:
            st.write(f"**GitHub:** {parsed_data.get('github_url', 'N/A')}")
            skills = parsed_data.get('skills', [])
            st.write(f"**Skills Found:** {len(skills)}")
            st.write(f"**Experience Entries:** {len(parsed_data.get('experience', []))}")
            st.write(f"**Education Entries:** {len(parsed_data.get('education', []))}")

        if skills:
            st.subheader("🛠️ Detected Skills")
            st.write(", ".join(skills[:30]))

st.markdown("---")
st.subheader("📚 Your Uploaded Resumes")
resumes = db.get_user_resumes(st.session_state.user['id'])
if resumes:
    for r in resumes:
        with st.expander(f"📄 {r['original_name']} — {r['uploaded_at'][:10]}"):
            col1, col2, col3 = st.columns(3)
            col1.write(f"Type: `{r['file_type'].upper()}`")
            col2.write(f"Size: {r['file_size']//1024} KB")
            if col3.button("Select", key=f"sel_{r['id']}"):
                st.session_state['current_resume_id'] = r['id']
                parsed = db.get_parsed_data(r['id'])
                if parsed: st.session_state['parsed_data'] = parsed
                st.success(f"Resume #{r['id']} selected!")
else:
    st.info("No resumes uploaded yet.")