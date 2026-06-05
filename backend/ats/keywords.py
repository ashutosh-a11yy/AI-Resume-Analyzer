from typing import Dict, List

TECH_KEYWORDS = {
    'python': 10, 'java': 9, 'javascript': 9, 'typescript': 8,
    'react': 9, 'node': 8, 'django': 8, 'flask': 7, 'fastapi': 8,
    'sql': 9, 'nosql': 7, 'mongodb': 7, 'postgresql': 8, 'mysql': 7,
    'aws': 9, 'azure': 8, 'gcp': 8, 'docker': 9, 'kubernetes': 9,
    'machine learning': 10, 'deep learning': 9, 'nlp': 8, 'tensorflow': 8,
    'pytorch': 8, 'scikit-learn': 7, 'pandas': 7, 'numpy': 7,
    'git': 8, 'linux': 7, 'api': 8, 'microservices': 8, 'ci/cd': 8,
    'agile': 7, 'scrum': 6, 'devops': 8, 'rest': 7, 'graphql': 7,
}

SOFT_SKILL_KEYWORDS = {
    'leadership': 8, 'communication': 7, 'teamwork': 6, 'problem solving': 8,
    'analytical': 7, 'collaboration': 6, 'adaptable': 6, 'creative': 6,
    'organized': 5, 'detail oriented': 6, 'time management': 6,
}

EXPERIENCE_KEYWORDS = [
    'years of experience', 'year experience', 'proven track record',
    'hands-on', 'proficient', 'expertise', 'skilled', 'knowledge of',
    'familiar with', 'experience in', 'worked with', 'background in'
]

EDUCATION_KEYWORDS = [
    'bachelor', "bachelor's", 'b.tech', 'b.e', 'b.sc',
    'master', "master's", 'm.tech', 'm.e', 'm.sc',
    'phd', 'doctorate', 'mba', 'degree', 'diploma',
    'certification', 'certified', 'graduate', 'postgraduate'
]

ACHIEVEMENT_KEYWORDS = [
    'increased', 'decreased', 'improved', 'reduced', 'achieved',
    'delivered', 'optimized', 'accelerated', 'generated', 'saved',
    'led', 'managed', 'built', 'developed', 'created', 'launched'
]

class KeywordAnalyzer:
    def __init__(self):
        self.tech_keywords = TECH_KEYWORDS
        self.soft_skills = SOFT_SKILL_KEYWORDS
        self.experience_kw = EXPERIENCE_KEYWORDS
        self.education_kw = EDUCATION_KEYWORDS
        self.achievement_kw = ACHIEVEMENT_KEYWORDS

    def analyze_keywords(self, text: str) -> Dict:
        text_lower = text.lower()
        results = {
            'tech_keywords_found': [],
            'soft_skills_found': [],
            'experience_indicators': [],
            'education_indicators': [],
            'achievement_indicators': [],
            'keyword_density_score': 0
        }

        for kw, weight in self.tech_keywords.items():
            if kw in text_lower:
                results['tech_keywords_found'].append({'keyword': kw, 'weight': weight})

        for kw, weight in self.soft_skills.items():
            if kw in text_lower:
                results['soft_skills_found'].append({'keyword': kw, 'weight': weight})

        results['experience_indicators'] = [kw for kw in self.experience_kw if kw in text_lower]
        results['education_indicators'] = [kw for kw in self.education_kw if kw in text_lower]
        results['achievement_indicators'] = [kw for kw in self.achievement_kw if kw in text_lower]

        total_weight = sum(k['weight'] for k in results['tech_keywords_found'])
        results['keyword_density_score'] = min(100, total_weight * 2)

        return results

    def get_missing_keywords(self, text: str, job_description: str) -> List[str]:
        text_lower = text.lower()
        jd_lower = job_description.lower()
        missing = []
        for kw in self.tech_keywords:
            if kw in jd_lower and kw not in text_lower:
                missing.append(kw)
        return missing

    def calculate_keyword_match_score(self, resume_text: str, jd_text: str) -> float:
        resume_lower = resume_text.lower()
        jd_lower = jd_text.lower()
        total_weight = 0
        matched_weight = 0
        for kw, weight in self.tech_keywords.items():
            if kw in jd_lower:
                total_weight += weight
                if kw in resume_lower:
                    matched_weight += weight
        if total_weight == 0:
            return 50.0
        return round((matched_weight / total_weight) * 100, 2)