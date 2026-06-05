import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from backend.utils.database import Database
from backend.auth.authentication import Authentication

st.set_page_config(page_title="Admin Panel", page_icon="⚙️", layout="wide")
if not st.session_state.get('authenticated'): st.error("Please login first."); st.stop()
if st.session_state.user.get('role') != 'admin': st.error("❌ Admin access required."); st.stop()

db = Database()
auth = Authentication()
st.title("⚙️ Admin Panel")
st.markdown("---")

tab1, tab2, tab3 = st.tabs(["👥 Users", "📊 System Stats", "➕ Create Admin"])

with tab1:
    st.subheader("All Users")
    users = db.get_all_users()
    for u in users:
        with st.expander(f"👤 {u['username']} ({u['email']}) — {u['role'].upper()}"):
            col1, col2, col3 = st.columns(3)
            col1.write(f"**ID:** {u['id']}")
            col2.write(f"**Active:** {'✅' if u['is_active'] else '❌'}")
            col3.write(f"**Created:** {str(u['created_at'])[:10]}")
            if u['is_active'] and u['id'] != st.session_state.user['id']:
                if st.button(f"Deactivate {u['username']}", key=f"del_{u['id']}"):
                    db.delete_user(u['id'])
                    st.success(f"User {u['username']} deactivated.")
                    st.rerun()

with tab2:
    st.subheader("System Statistics")
    all_users = db.get_all_users()
    active_users = [u for u in all_users if u['is_active']]
    col1, col2 = st.columns(2)
    col1.metric("Total Users", len(all_users))
    col2.metric("Active Users", len(active_users))

with tab3:
    st.subheader("Create Admin User")
    with st.form("create_admin"):
        username = st.text_input("Username")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Create Admin")
        if submitted:
            result = auth.register(username, email, password, role='admin')
            if result['success']:
                st.success(f"✅ Admin '{username}' created!")
            else:
                st.error(f"❌ {result['error']}")