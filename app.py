import subprocess
import sys
import os

def main():
    os.makedirs('data/resumes', exist_ok=True)
    os.makedirs('data/reports', exist_ok=True)
    os.makedirs('data/models', exist_ok=True)
    os.makedirs('logs', exist_ok=True)

    # Initialize DB
    try:
        from backend.utils.database import Database
        db = Database()
        db.initialize_database()
        print("✅ Database initialized")
    except Exception as e:
        print(f"⚠️ DB init warning: {e}")

    # Launch Streamlit
    frontend_app = os.path.join('frontend', 'app.py')
    subprocess.run([
        sys.executable, '-m', 'streamlit', 'run', frontend_app,
        '--server.port', '8501',
        '--server.address', 'localhost',
        '--theme.primaryColor', '#6c63ff',
        '--theme.backgroundColor', '#0e1117',
        '--theme.secondaryBackgroundColor', '#1a1a2e',
        '--theme.textColor', '#ffffff',
    ])

if __name__ == '__main__':
    main()