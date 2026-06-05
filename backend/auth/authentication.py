import bcrypt
import secrets
from datetime import datetime, timedelta
from typing import Optional, Dict
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from backend.utils.database import Database

class Authentication:
    def __init__(self):
        self.db = Database()
        self.sessions = {}
    
    def register(self, username: str, email: str, password: str, role: str = 'user') -> Dict:
        if len(username) < 3:
            return {'success': False, 'error': 'Username must be at least 3 characters'}
        if len(password) < 6:
            return {'success': False, 'error': 'Password must be at least 6 characters'}
        if '@' not in email:
            return {'success': False, 'error': 'Invalid email format'}
        
        if self.db.get_user_by_username(username):
            return {'success': False, 'error': 'Username already exists'}
        if self.db.get_user_by_email(email):
            return {'success': False, 'error': 'Email already registered'}
        
        try:
            user_id = self.db.create_user(username, email, password, role)
            return {'success': True, 'user_id': user_id, 'username': username}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def login(self, username: str, password: str) -> Dict:
        user = self.db.verify_user_login(username, password)
        if user:
            session_token = secrets.token_hex(32)
            self.sessions[session_token] = {
                'user_id': user['id'],
                'username': user['username'],
                'email': user['email'],
                'role': user['role'],
                'expires': datetime.now() + timedelta(hours=24)
            }
            return {'success': True, 'token': session_token, 'user': user}
        return {'success': False, 'error': 'Invalid username or password'}
    
    def logout(self, token: str) -> Dict:
        if token in self.sessions:
            del self.sessions[token]
            return {'success': True}
        return {'success': False, 'error': 'Invalid session'}
    
    def validate_session(self, token: str) -> Optional[Dict]:
        session = self.sessions.get(token)
        if session and session['expires'] > datetime.now():
            return session
        return None
    
    def get_current_user(self, token: str) -> Optional[Dict]:
        session = self.validate_session(token)
        if session:
            return self.db.get_user_by_id(session['user_id'])
        return None
    
    def is_admin(self, token: str) -> bool:
        session = self.validate_session(token)
        return session and session.get('role') == 'admin'

auth = Authentication()