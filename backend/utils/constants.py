APP_NAME = "AI Resume Analyzer"
APP_VERSION = "1.0.0"

SUPPORTED_FILE_TYPES = ['pdf', 'docx']
MAX_FILE_SIZE_MB = 10
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024

SCORE_THRESHOLDS = {
    'excellent': 80,
    'good': 60,
    'average': 40,
    'poor': 0
}

CAREER_LEVELS = ['Fresher', 'Junior', 'Mid-Level', 'Senior', 'Expert']

PAGE_ICONS = {
    'dashboard': '📊',
    'upload': '📤',
    'ats': '🎯',
    'job_match': '💼',
    'skill_gap': '📈',
    'career': '🚀',
    'ranking': '🏆',
    'interview': '💬',
    'linkedin': '🔗',
    'github': '🐱',
    'reports': '📋',
    'admin': '⚙️',
}

COLORS = {
    'primary': '#6c63ff',
    'success': '#28a745',
    'warning': '#ffc107',
    'danger': '#dc3545',
    'info': '#17a2b8',
    'dark': '#343a40',
    'light': '#f8f9fa',
}