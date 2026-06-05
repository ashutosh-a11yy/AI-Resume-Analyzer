import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME = "AI Resume Analyzer"
    VERSION = "1.0.0"
    
    DATABASE_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'resume_analyzer.db')
    RESUMES_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'resumes')
    REPORTS_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'reports')
    MODELS_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'models')
    LOGS_DIR = os.path.join(os.path.dirname(__file__), '..', 'logs')
    
    SESSION_SECRET = os.getenv('SESSION_SECRET', 'your-secret-key-change-in-production')
    MAX_UPLOAD_SIZE = 10 * 1024 * 1024
    
    NLTK_DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'nltk_data')
    
    ACTION_VERBS = [
        'achieved', 'acted', 'administered', 'analyzed', 'attended', 'built', 'captained',
        'cast', 'collected', 'compiled', 'conducted', 'contracted', 'coordinated', 'created',
        'decorated', 'designed', 'developed', 'directed', 'drafted', 'educated', 'edited',
        'employed', 'enabled', 'enchanced', 'encouraged', 'executed', 'expanded', 'facilitated',
        'founded', 'generated', 'guided', 'identified', 'implemented', 'improved', 'increased',
        'initiated', 'innovated', 'installed', 'integrated', 'invented', 'launched', 'led',
        'managed', 'mastered', 'modified', 'negotiated', 'operated', 'organized', 'originated',
        'performed', 'planned', 'prepared', 'presented', 'produced', 'programmed', 'promoted',
        'proposed', 'provided', 'published', 'purchased', 'recommended', 'reduced', 'reorganized',
        'represented', 'resolved', 'revised', 'scheduled', 'simplified', 'solved', 'spoke',
        'standardized', 'started', 'Strengthened', 'supervised', 'suggested', 'supported',
        'targeted', 'trained', 'transformed', 'translated', 'typed', 'unified', 'updated',
        'used', 'utilized', 'validated', 'validated', 'wrote'
    ]
    
    SKILL_CATEGORIES = {
        'Programming Languages': ['Python', 'Java', 'C++', 'JavaScript', 'TypeScript', 'Go', 'Rust', 'Ruby', 'PHP', 'Swift', 'Kotlin'],
        'Web Frameworks': ['React', 'Angular', 'Vue.js', 'Django', 'Flask', 'FastAPI', 'Node.js', 'Express', 'Spring Boot'],
        'Data Science': ['Pandas', 'NumPy', 'Scikit-learn', 'TensorFlow', 'PyTorch', 'Keras', 'Matplotlib', 'Seaborn'],
        'Databases': ['SQL', 'MySQL', 'PostgreSQL', 'MongoDB', 'Redis', 'SQLite', 'Oracle', 'DynamoDB'],
        'Cloud Platforms': ['AWS', 'Azure', 'GCP', 'Google Cloud', 'IBM Cloud', 'DigitalOcean'],
        'DevOps Tools': ['Docker', 'Kubernetes', 'Jenkins', 'GitLab CI', 'GitHub Actions', 'Terraform', 'Ansible'],
        'ML/AI': ['Machine Learning', 'Deep Learning', 'NLP', 'Computer Vision', 'LLM', 'Transformers', 'BERT', 'GPT'],
        'Soft Skills': ['Communication', 'Leadership', 'Teamwork', 'Problem Solving', 'Critical Thinking', 'Adaptability'],
    }
    
    ATS_KEYWORDS = {
        'technical': ['API', 'database', 'algorithm', 'framework', 'architecture', 'microservices', 'REST', 'GraphQL'],
        'experience': ['years of experience', 'proven track record', 'demonstrated', 'hands-on experience'],
        'education': ['bachelor', 'master', 'phd', 'degree', 'certification', 'graduated'],
        'achievements': ['increased', 'decreased', 'improved', 'reduced', 'achieved', 'exceeded', 'optimized'],
    }
    
    GRADES = {
        (90, 100): 'A+',
        (80, 89): 'A',
        (70, 79): 'B+',
        (60, 69): 'B',
        (50, 59): 'C+',
        (40, 49): 'C',
        (30, 39): 'D',
        (0, 29): 'F'
    }
    
    @classmethod
    def get_grade(cls, score):
        for (min_score, max_score), grade in cls.GRADES.items():
            if min_score <= score <= max_score:
                return grade
        return 'F'
    
    @classmethod
    def ensure_dirs(cls):
        os.makedirs(cls.RESUMES_DIR, exist_ok=True)
        os.makedirs(cls.REPORTS_DIR, exist_ok=True)
        os.makedirs(cls.MODELS_DIR, exist_ok=True)
        os.makedirs(cls.LOGS_DIR, exist_ok=True)