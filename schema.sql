CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT DEFAULT 'user',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP,
    is_active BOOLEAN DEFAULT 1
);

CREATE TABLE IF NOT EXISTS resumes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    filename TEXT NOT NULL,
    original_name TEXT NOT NULL,
    file_path TEXT NOT NULL,
    file_type TEXT NOT NULL,
    file_size INTEGER,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT 1,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS resume_versions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    resume_id INTEGER NOT NULL,
    version_number INTEGER NOT NULL,
    filename TEXT NOT NULL,
    file_path TEXT NOT NULL,
    changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    change_description TEXT,
    FOREIGN KEY (resume_id) REFERENCES resumes(id)
);

CREATE TABLE IF NOT EXISTS parsed_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    resume_id INTEGER NOT NULL,
    name TEXT,
    email TEXT,
    phone TEXT,
    linkedin_url TEXT,
    github_url TEXT,
    portfolio_url TEXT,
    summary TEXT,
    skills TEXT,
    education TEXT,
    experience TEXT,
    projects TEXT,
    certifications TEXT,
    achievements TEXT,
    publications TEXT,
    parsed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (resume_id) REFERENCES resumes(id)
);

CREATE TABLE IF NOT EXISTS analysis_reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    resume_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    ats_score REAL,
    ats_grade TEXT,
    completeness_score REAL,
    contact_score REAL,
    skills_score REAL,
    experience_score REAL,
    education_score REAL,
    formatting_score REAL,
    keywords_score REAL,
    overall_score REAL,
    missing_sections TEXT,
    suggestions TEXT,
    job_match_score REAL,
    matching_skills TEXT,
    missing_skills TEXT,
    career_recommendations TEXT,
    report_path TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (resume_id) REFERENCES resumes(id),
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS job_descriptions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    company TEXT,
    description TEXT NOT NULL,
    required_skills TEXT,
    preferred_skills TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS candidate_rankings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_description_id INTEGER NOT NULL,
    resume_id INTEGER NOT NULL,
    rank INTEGER,
    match_score REAL,
    ats_score REAL,
    experience_years REAL,
    skill_match_count INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (job_description_id) REFERENCES job_descriptions(id),
    FOREIGN KEY (resume_id) REFERENCES resumes(id)
);

CREATE TABLE IF NOT EXISTS interview_questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    resume_id INTEGER NOT NULL,
    question_type TEXT NOT NULL,
    category TEXT,
    question TEXT NOT NULL,
    difficulty TEXT,
    skills_related TEXT,
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (resume_id) REFERENCES resumes(id)
);

CREATE TABLE IF NOT EXISTS linkedin_analysis (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    profile_url TEXT,
    headline TEXT,
    about_section TEXT,
    skills TEXT,
    experience_summary TEXT,
    optimization_suggestions TEXT,
    score REAL,
    analyzed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS github_analysis (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    profile_url TEXT,
    username TEXT,
    repository_count INTEGER,
    languages TEXT,
    contribution_graph TEXT,
    top_repos TEXT,
    portfolio_suggestions TEXT,
    score REAL,
    analyzed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS skill_categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    skill_name TEXT UNIQUE NOT NULL,
    category TEXT NOT NULL,
    proficiency_level TEXT,
    is_trending BOOLEAN DEFAULT 0
);

CREATE TABLE IF NOT EXISTS career_paths (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    career_name TEXT UNIQUE NOT NULL,
    description TEXT,
    required_skills TEXT,
    average_salary TEXT,
    growth_rate TEXT,
    difficulty_level TEXT
);

INSERT OR IGNORE INTO career_paths (
    career_name,
    description,
    required_skills,
    average_salary,
    growth_rate,
    difficulty_level
) VALUES
('Software Engineer', 'Designs and develops software applications', 'Python,Java,C++,Algorithms,Data Structures,GIT', '$95,000 - $150,000', '22%', 'Medium'),
('Full Stack Developer', 'Develops both frontend and backend web applications', 'JavaScript,React,Node.js,Python,Databases,HTML/CSS', '$90,000 - $140,000', '25%', 'Medium'),
('Backend Developer', 'Focuses on server-side application logic', 'Python,Java,Node.js,Databases,APIs,Microservices', '$95,000 - $155,000', '23%', 'Medium'),
('Frontend Developer', 'Creates user-facing web applications', 'JavaScript,React,Vue.js,HTML,CSS,TypeScript', '$85,000 - $130,000', '24%', 'Easy'),
('Data Analyst', 'Analyzes data to help businesses make decisions', 'Python,SQL,Excel,Statistics,Tableau,Power BI', '$70,000 - $110,000', '25%', 'Easy'),
('Data Scientist', 'Builds predictive models and analyzes complex data', 'Python,R,Machine Learning,Statistics,SQL,Deep Learning', '$100,000 - $170,000', '35%', 'Hard'),
('ML Engineer', 'Deploys machine learning models to production', 'Python,TensorFlow,PyTorch,Machine Learning,MLops,Docker', '$120,000 - $200,000', '40%', 'Hard'),
('AI Engineer', 'Develops AI-powered applications and systems', 'Python,Deep Learning,NLP,Computer Vision,LLMs,PyTorch', '$130,000 - $220,000', '45%', 'Hard'),
('Cloud Engineer', 'Manages cloud infrastructure and services', 'AWS,Azure,GCP,Docker,Kubernetes,DevOps', '$100,000 - $160,000', '28%', 'Medium'),
('DevOps Engineer', 'Automates software deployment and infrastructure', 'Linux,Docker,Kubernetes,CI/CD,AWS,Python', '$105,000 - $170,000', '30%', 'Medium'),
('Cybersecurity Analyst', 'Protects systems from cyber threats', 'Network Security,Python,Linux,Cloud Security,SIEM', '$90,000 - $150,000', '32%', 'Hard'),
('Business Analyst', 'Analyzes business processes and requirements', 'SQL,Excel,Data Analysis,Communication,BPMN', '$75,000 - $120,000', '18%', 'Easy');