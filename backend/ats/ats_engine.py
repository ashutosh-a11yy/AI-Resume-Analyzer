import re
from typing import Dict, List, Any
from backend.ats.scoring import ScoreCalculator
from config.settings import Settings

class ATSEngine:
    def __init__(self):
        self.score_calculator = ScoreCalculator()
    
    def analyze_resume(self, parsed_data: Dict, job_description: str = None) -> Dict[str, Any]:
        ats_score = self.calculate_ats_score(parsed_data)
        
        report = {
            'ats_score': ats_score['overall'],
            'ats_grade': Settings.get_grade(ats_score['overall']),
            'score_breakdown': ats_score,
            'missing_sections': self.identify_missing_sections(parsed_data),
            'improvement_suggestions': self.generate_suggestions(parsed_data, ats_score),
            'contact_info_complete': self.check_contact_info(parsed_data),
            'resume_completeness': self.calculate_completeness(parsed_data),
            'action_verbs_used': self.count_action_verbs(parsed_data),
            'quantified_achievements': self.count_quantified_achievements(parsed_data),
        }
        
        if job_description:
            job_match = self.match_with_job_description(parsed_data, job_description)
            report.update(job_match)
        
        return report
    
    def calculate_ats_score(self, parsed_data: Dict) -> Dict[str, float]:
        scores = {}
        
        scores['contact'] = self.score_calculator.calculate_contact_score(parsed_data)
        scores['completeness'] = self.score_calculator.calculate_completeness_score(parsed_data)
        scores['skills'] = self.score_calculator.calculate_skills_score(parsed_data)
        scores['experience'] = self.score_calculator.calculate_experience_score(parsed_data)
        scores['education'] = self.score_calculator.calculate_education_score(parsed_data)
        scores['certifications'] = self.score_calculator.calculate_certifications_score(parsed_data)
        scores['projects'] = self.score_calculator.calculate_projects_score(parsed_data)
        scores['keywords'] = self.score_calculator.calculate_keywords_score(parsed_data)
        scores['formatting'] = self.score_calculator.calculate_formatting_score(parsed_data)
        scores['action_verbs'] = self.score_calculator.calculate_action_verbs_score(parsed_data)
        scores['achievements'] = self.score_calculator.calculate_achievements_score(parsed_data)
        
        weights = {
            'contact': 0.05,
            'completeness': 0.10,
            'skills': 0.20,
            'experience': 0.20,
            'education': 0.10,
            'certifications': 0.05,
            'projects': 0.05,
            'keywords': 0.10,
            'formatting': 0.05,
            'action_verbs': 0.05,
            'achievements': 0.05
        }
        
        overall = sum(scores[k] * weights[k] for k in scores)
        scores['overall'] = round(overall, 2)
        
        return scores
    
    def identify_missing_sections(self, parsed_data: Dict) -> List[str]:
        missing = []
        
        if not parsed_data.get('name'):
            missing.append('Name')
        if not parsed_data.get('email'):
            missing.append('Email')
        if not parsed_data.get('phone'):
            missing.append('Phone Number')
        if not parsed_data.get('linkedin_url') and not parsed_data.get('github_url'):
            missing.append('Professional Links (LinkedIn/GitHub)')
        if not parsed_data.get('summary'):
            missing.append('Professional Summary')
        if not parsed_data.get('skills') or len(parsed_data.get('skills', [])) < 5:
            missing.append('Skills Section (at least 5 skills)')
        if not parsed_data.get('education') or len(parsed_data.get('education', [])) == 0:
            missing.append('Education Section')
        if not parsed_data.get('experience') or len(parsed_data.get('experience', [])) == 0:
            missing.append('Experience Section')
        if not parsed_data.get('projects') or len(parsed_data.get('projects', [])) == 0:
            missing.append('Projects Section')
        if not parsed_data.get('certifications') or len(parsed_data.get('certifications', [])) == 0:
            missing.append('Certifications')
        
        return missing
    
    def generate_suggestions(self, parsed_data: Dict, scores: Dict) -> List[str]:
        suggestions = []
        
        if scores['contact'] < 80:
            suggestions.append("Add complete contact information: email, phone, LinkedIn, and GitHub")
        
        if scores['skills'] < 70:
            suggestions.append("Add more technical skills relevant to your target role")
            suggestions.append("Include industry-standard tools and technologies")
        
        if scores['experience'] < 60:
            suggestions.append("Add detailed work experience with company names and dates")
            suggestions.append("Use bullet points for each responsibility")
        
        if scores['action_verbs'] < 50:
            suggestions.append("Start bullet points with strong action verbs")
            suggestions.append(f"Use verbs like: {', '.join(Settings.ACTION_VERBS[:10])}")
        
        if scores['achievements'] < 40:
            suggestions.append("Quantify achievements with numbers and percentages")
            suggestions.append("Example: 'Increased sales by 25%' instead of 'Improved sales'")
        
        if not parsed_data.get('summary'):
            suggestions.append("Add a professional summary at the top of your resume")
        
        if len(parsed_data.get('skills', [])) < 10:
            suggestions.append("Include at least 10 relevant skills")
        
        suggestions.append("Keep resume length to 1-2 pages")
        suggestions.append("Use consistent formatting throughout")
        suggestions.append("Save as PDF for ATS compatibility")
        
        return suggestions[:10]
    
    def check_contact_info(self, parsed_data: Dict) -> Dict[str, bool]:
        return {
            'has_name': bool(parsed_data.get('name')),
            'has_email': bool(parsed_data.get('email')),
            'has_phone': bool(parsed_data.get('phone')),
            'has_linkedin': bool(parsed_data.get('linkedin_url')),
            'has_github': bool(parsed_data.get('github_url')),
        }
    
    def calculate_completeness(self, parsed_data: Dict) -> float:
        sections = ['name', 'email', 'phone', 'linkedin_url', 'github_url', 
                   'summary', 'skills', 'education', 'experience', 'projects']
        present = sum(1 for section in sections if parsed_data.get(section))
        return round((present / len(sections)) * 100, 2)
    
    def count_action_verbs(self, parsed_data: Dict) -> int:
        text = parsed_data.get('raw_text', '').lower()
        count = sum(1 for verb in Settings.ACTION_VERBS if verb.lower() in text)
        return count
    
    def count_quantified_achievements(self, parsed_data: Dict) -> int:
        text = parsed_data.get('raw_text', '')
        pattern = r'\d+\s*(%|\$|million|thousand|k|x)'
        matches = re.findall(pattern, text, re.IGNORECASE)
        return len(matches)
    
    def match_with_job_description(self, parsed_data: Dict, job_description: str) -> Dict[str, Any]:
        from backend.nlp.similarity import SimilarityEngine
        
        similarity = SimilarityEngine()
        
        resume_skills = set(parsed_data.get('skills', []))
        jd_skills = similarity.extract_skills(job_description)
        
        matching_skills = list(resume_skills & jd_skills)
        missing_skills = list(jd_skills - resume_skills)
        
        match_percentage = similarity.calculate_match_percentage(resume_skills, jd_skills)
        semantic_score = similarity.calculate_semantic_similarity(
            parsed_data.get('raw_text', ''), job_description
        )
        
        recommended_keywords = similarity.recommend_keywords(job_description)
        
        return {
            'job_match_score': round(match_percentage, 2),
            'semantic_similarity': round(semantic_score, 2),
            'matching_skills': matching_skills[:15],
            'missing_skills': missing_skills[:15],
            'recommended_keywords': recommended_keywords[:10],
            'skills_match_count': len(matching_skills),
            'total_required_skills': len(jd_skills)
        }