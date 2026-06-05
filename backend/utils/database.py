import sqlite3
import os
from contextlib import contextmanager
from datetime import datetime
import bcrypt
import hashlib
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from config.settings import Settings

class Database:
    _instance = None
    _connection = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not hasattr(self, 'initialized'):
            self.db_path = Settings.DATABASE_PATH
            os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
            self.initialized = True
    
    @contextmanager
    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def initialize_database(self):
        schema_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'schema.sql')
        if os.path.exists(schema_path):
            with open(schema_path, 'r') as f:
                schema = f.read()
            with self.get_connection() as conn:
                conn.executescript(schema)
    
    def hash_password(self, password):
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    def verify_password(self, password, hashed):
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    
    def create_user(self, username, email, password, role='user'):
        password_hash = self.hash_password(password)
        with self.get_connection() as conn:
            cursor = conn.execute(
                'INSERT INTO users (username, email, password_hash, role) VALUES (?, ?, ?, ?)',
                (username, email, password_hash, role)
            )
            return cursor.lastrowid
    
    def get_user_by_username(self, username):
        with self.get_connection() as conn:
            user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
            return dict(user) if user else None
    
    def get_user_by_email(self, email):
        with self.get_connection() as conn:
            user = conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
            return dict(user) if user else None
    
    def get_user_by_id(self, user_id):
        with self.get_connection() as conn:
            user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
            return dict(user) if user else None
    
    def verify_user_login(self, username, password):
        user = self.get_user_by_username(username)
        if user and self.verify_password(password, user['password_hash']):
            if user['is_active']:
                conn = sqlite3.connect(self.db_path)
                conn.execute('UPDATE users SET last_login = ? WHERE id = ?', (datetime.now(), user['id']))
                conn.commit()
                conn.close()
                return user
        return None
    
    def upload_resume(self, user_id, filename, original_name, file_path, file_type, file_size):
        with self.get_connection() as conn:
            cursor = conn.execute(
                'INSERT INTO resumes (user_id, filename, original_name, file_path, file_type, file_size) VALUES (?, ?, ?, ?, ?, ?)',
                (user_id, filename, original_name, file_path, file_type, file_size)
            )
            return cursor.lastrowid
    
    def get_user_resumes(self, user_id):
        with self.get_connection() as conn:
            resumes = conn.execute('SELECT * FROM resumes WHERE user_id = ? AND is_active = 1 ORDER BY uploaded_at DESC', (user_id,)).fetchall()
            return [dict(r) for r in resumes]
    
    def get_resume_by_id(self, resume_id):
        with self.get_connection() as conn:
            resume = conn.execute('SELECT * FROM resumes WHERE id = ?', (resume_id,)).fetchone()
            return dict(resume) if resume else None
    
    def save_parsed_data(self, resume_id, parsed_data):
        with self.get_connection() as conn:
            conn.execute(
                '''INSERT OR REPLACE INTO parsed_data 
                   (resume_id, name, email, phone, linkedin_url, github_url, portfolio_url, 
                    summary, skills, education, experience, projects, certifications, achievements, publications)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                (resume_id, parsed_data.get('name'), parsed_data.get('email'), parsed_data.get('phone'),
                 parsed_data.get('linkedin_url'), parsed_data.get('github_url'), parsed_data.get('portfolio_url'),
                 parsed_data.get('summary'), str(parsed_data.get('skills', [])), 
                 str(parsed_data.get('education', [])), str(parsed_data.get('experience', [])),
                 str(parsed_data.get('projects', [])), str(parsed_data.get('certifications', [])),
                 str(parsed_data.get('achievements', [])), str(parsed_data.get('publications', [])))
            )
    
    def get_parsed_data(self, resume_id):
        with self.get_connection() as conn:
            data = conn.execute('SELECT * FROM parsed_data WHERE resume_id = ?', (resume_id,)).fetchone()
            return dict(data) if data else None
    
    def save_analysis_report(self, resume_id, user_id, report_data):
        with self.get_connection() as conn:
            cursor = conn.execute(
                '''INSERT INTO analysis_reports 
                   (resume_id, user_id, ats_score, ats_grade, completeness_score, contact_score, 
                    skills_score, experience_score, education_score, formatting_score, keywords_score,
                    overall_score, missing_sections, suggestions, job_match_score, matching_skills, 
                    missing_skills, career_recommendations, report_path)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                (resume_id, user_id, report_data.get('ats_score'), report_data.get('ats_grade'),
                 report_data.get('completeness_score'), report_data.get('contact_score'),
                 report_data.get('skills_score'), report_data.get('experience_score'),
                 report_data.get('education_score'), report_data.get('formatting_score'),
                 report_data.get('keywords_score'), report_data.get('overall_score'),
                 str(report_data.get('missing_sections', [])),
                 str(report_data.get('suggestions', [])),
                 report_data.get('job_match_score'),
                 str(report_data.get('matching_skills', [])),
                 str(report_data.get('missing_skills', [])),
                 str(report_data.get('career_recommendations', [])),
                 report_data.get('report_path'))
            )
            return cursor.lastrowid
    
    def get_analysis_reports(self, user_id, resume_id=None):
        with self.get_connection() as conn:
            if resume_id:
                reports = conn.execute(
                    'SELECT * FROM analysis_reports WHERE user_id = ? AND resume_id = ? ORDER BY created_at DESC',
                    (user_id, resume_id)
                ).fetchall()
            else:
                reports = conn.execute(
                    'SELECT * FROM analysis_reports WHERE user_id = ? ORDER BY created_at DESC',
                    (user_id,)
                ).fetchall()
            return [dict(r) for r in reports]
    
    def save_job_description(self, user_id, title, company, description, required_skills=None, preferred_skills=None):
        with self.get_connection() as conn:
            cursor = conn.execute(
                'INSERT INTO job_descriptions (user_id, title, company, description, required_skills, preferred_skills) VALUES (?, ?, ?, ?, ?, ?)',
                (user_id, title, company, description, str(required_skills or []), str(preferred_skills or []))
            )
            return cursor.lastrowid
    
    def get_job_descriptions(self, user_id):
        with self.get_connection() as conn:
            jobs = conn.execute('SELECT * FROM job_descriptions WHERE user_id = ? ORDER BY created_at DESC', (user_id,)).fetchall()
            return [dict(j) for j in jobs]
    
    def get_all_users(self):
        with self.get_connection() as conn:
            users = conn.execute('SELECT * FROM users ORDER BY created_at DESC').fetchall()
            return [dict(u) for u in users]
    
    def delete_user(self, user_id):
        with self.get_connection() as conn:
            conn.execute('UPDATE users SET is_active = 0 WHERE id = ?', (user_id,))
    
    def get_statistics(self, user_id):
        with self.get_connection() as conn:
            resume_count = conn.execute('SELECT COUNT(*) FROM resumes WHERE user_id = ?', (user_id,)).fetchone()[0]
            report_count = conn.execute('SELECT COUNT(*) FROM analysis_reports WHERE user_id = ?', (user_id,)).fetchone()[0]
            avg_score = conn.execute('SELECT AVG(ats_score) FROM analysis_reports WHERE user_id = ?', (user_id,)).fetchone()[0]
            return {
                'total_resumes': resume_count,
                'total_analyses': report_count,
                'average_score': round(avg_score or 0, 2)
            }