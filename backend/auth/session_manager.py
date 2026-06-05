import secrets
from datetime import datetime, timedelta
from typing import Optional, Dict

class SessionManager:
    def __init__(self, session_duration_hours: int = 24):
        self._sessions: Dict[str, Dict] = {}
        self.duration = timedelta(hours=session_duration_hours)

    def create_session(self, user_data: Dict) -> str:
        token = secrets.token_hex(32)
        self._sessions[token] = {
            **user_data,
            'created_at': datetime.now(),
            'expires_at': datetime.now() + self.duration
        }
        return token

    def get_session(self, token: str) -> Optional[Dict]:
        session = self._sessions.get(token)
        if session and session['expires_at'] > datetime.now():
            return session
        if token in self._sessions:
            del self._sessions[token]
        return None

    def delete_session(self, token: str) -> bool:
        if token in self._sessions:
            del self._sessions[token]
            return True
        return False

    def refresh_session(self, token: str) -> bool:
        session = self._sessions.get(token)
        if session:
            session['expires_at'] = datetime.now() + self.duration
            return True
        return False

    def cleanup_expired(self):
        now = datetime.now()
        expired = [t for t, s in self._sessions.items() if s['expires_at'] <= now]
        for token in expired:
            del self._sessions[token]

    def is_valid(self, token: str) -> bool:
        return self.get_session(token) is not None