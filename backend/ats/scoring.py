import re
from typing import Dict, List
from config.settings import Settings

class ScoreCalculator:
    def __init__(self):
        self.action_verbs = Settings.ACTION_VERBS
    
    def calculate_contact_score(self, parsed_data: Dict) -> float:
        score = 0
        max_score = 100
        
        if parsed_data.get('name'):
            score += 20
        if parsed_data.get('email'):
            score += 25
        if parsed_data.get('phone'):
            score += 25
        if parsed_data.get('linkedin_url'):
            score += 15
        if parsed_data.get('github_url'):
            score += 15
        
        return round(score, 2)
    
    def calculate_completeness_score(self, parsed_data: Dict) -> float:
        sections = ['name', 'email', 'phone', 'summary', 'skills', 
                   'education', 'experience', 'projects', 'certifications']
        present = sum(1 for section in sections if parsed_data.get(section))
        return round((present / len(sections)) * 100, 2)
    
    def calculate_skills_score(self, parsed_data: Dict) -> float:
        skills = parsed_data.get('skills', [])
        num_skills = len(skills)
        
        if num_skills >= 15:
            return 100
        elif num_skills >= 10:
            return 85
        elif num_skills >= 7:
            return 70
        elif num_skills >= 5:
            return 55
        elif num_skills >= 3:
            return 40
        else:
            return 20
    
    def calculate_experience_score(self, parsed_data: Dict) -> float:
        experience = parsed_data.get('experience', [])
        num_jobs = len(experience)
        
        if num_jobs >= 5:
            return 100
        elif num_jobs >= 3:
            return 80
        elif num_jobs >= 2:
            return 60
        elif num_jobs >= 1:
            return 40
        else:
            return 10
    
    def calculate_education_score(self, parsed_data: Dict) -> float:
        education = parsed_data.get('education', [])
        num_education = len(education)
        
        if num_education >= 3:
            return 100
        elif num_education >= 2:
            return 75
        elif num_education >= 1:
            return 50
        else:
            return 20
    
    def calculate_certifications_score(self, parsed_data: Dict) -> float:
        certifications = parsed_data.get('certifications', [])
        num_certs = len(certifications)
        
        if num_certs >= 5:
            return 100
        elif num_certs >= 3:
            return 75
        elif num_certs >= 1:
            return 50
        else:
            return 20
    
    def calculate_projects_score(self, parsed_data: Dict) -> float:
        projects = parsed_data.get('projects', [])
        num_projects = len(projects)
        
        if num_projects >= 5:
            return 100
        elif num_projects >= 3:
            return 75
        elif num_projects >= 1:
            return 50
        else:
            return 20
    
    def calculate_keywords_score(self, parsed_data: Dict) -> float:
        text = parsed_data.get('raw_text', '').lower()
        
        keyword_count = 0
        for category, keywords in Settings.ATS_KEYWORDS.items():
            for keyword in keywords:
                if keyword.lower() in text:
                    keyword_count += 1
        
        if keyword_count >= 15:
            return 100
        elif keyword_count >= 10:
            return 80
        elif keyword_count >= 5:
            return 60
        elif keyword_count >= 3:
            return 40
        else:
            return 20
    
    def calculate_formatting_score(self, parsed_data: Dict) -> float:
        text = parsed_data.get('raw_text', '')
        score = 50
        
        has_bullet_points = bool(re.search(r'[\u2022\u2013\u2014\-]\s', text))
        has_sections = bool(re.search(r'(?:SUMMARY|EXPERIENCE|EDUCATION|SKILLS)', text, re.IGNORECASE))
        
        if has_bullet_points:
            score += 20
        if has_sections:
            score += 20
        if score >= 90:
            score = 90
        
        return score
    
    def calculate_action_verbs_score(self, parsed_data: Dict) -> float:
        text = parsed_data.get('raw_text', '').lower()
        count = sum(1 for verb in self.action_verbs if verb.lower() in text)
        
        if count >= 20:
            return 100
        elif count >= 15:
            return 85
        elif count >= 10:
            return 70
        elif count >= 5:
            return 50
        elif count >= 3:
            return 35
        else:
            return 20
    
    def calculate_achievements_score(self, parsed_data: Dict) -> float:
        text = parsed_data.get('raw_text', '')
        pattern = r'\d+\s*(%|\$|million|thousand|k|x)'
        matches = re.findall(pattern, text, re.IGNORECASE)
        count = len(matches)
        
        if count >= 10:
            return 100
        elif count >= 7:
            return 85
        elif count >= 5:
            return 70
        elif count >= 3:
            return 50
        elif count >= 1:
            return 30
        else:
            return 10