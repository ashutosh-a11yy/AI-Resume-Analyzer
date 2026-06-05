import re
from typing import Dict, List, Any
from backend.nlp.similarity import SimilarityEngine

class JobMatcher:
    def __init__(self):
        self.similarity = SimilarityEngine()

    def match_resume_to_job(self, parsed_data: Dict, job_description: str, job_title: str = '') -> Dict[str, Any]:
        resume_skills = set(s.lower() for s in parsed_data.get('skills', []))
        jd_skills = self.similarity.extract_skills(job_description)
        jd_skills_lower = set(s.lower() for s in jd_skills)

        matching_skills = [s for s in parsed_data.get('skills', []) if s.lower() in jd_skills_lower]
        missing_skills = [s for s in jd_skills if s.lower() not in resume_skills]

        skill_match = self.similarity.calculate_match_percentage(resume_skills, jd_skills_lower)
        text_similarity = self.similarity.calculate_tfidf_similarity(
            parsed_data.get('raw_text', ''), job_description
        )

        overall_match = round((skill_match * 0.6 + text_similarity * 0.4), 2)

        keywords_to_add = self.similarity.recommend_keywords(job_description)

        return {
            'job_title': job_title,
            'overall_match_score': overall_match,
            'skill_match_score': round(skill_match, 2),
            'text_similarity_score': round(text_similarity, 2),
            'matching_skills': matching_skills[:15],
            'missing_skills': missing_skills[:15],
            'recommended_keywords': keywords_to_add[:10],
            'match_grade': self._get_match_grade(overall_match),
            'should_apply': overall_match >= 60,
            'improvement_tips': self._get_improvement_tips(overall_match, missing_skills)
        }

    def rank_candidates(self, job_description: str, resumes: List[Dict]) -> List[Dict]:
        ranked = []
        for resume in resumes:
            match = self.match_resume_to_job(resume.get('parsed_data', {}), job_description)
            ranked.append({
                'resume_id': resume.get('id'),
                'candidate_name': resume.get('name', 'Unknown'),
                'match_score': match['overall_match_score'],
                'skill_match': match['skill_match_score'],
                'matching_skills': match['matching_skills'],
                'missing_skills': match['missing_skills'],
            })
        ranked.sort(key=lambda x: x['match_score'], reverse=True)
        for i, r in enumerate(ranked):
            r['rank'] = i + 1
        return ranked

    def _get_match_grade(self, score: float) -> str:
        if score >= 85: return '🌟 Excellent Match'
        elif score >= 70: return '✅ Good Match'
        elif score >= 55: return '⚠️ Moderate Match'
        elif score >= 40: return '🔶 Weak Match'
        else: return '❌ Poor Match'

    def _get_improvement_tips(self, score: float, missing_skills: List[str]) -> List[str]:
        tips = []
        if missing_skills:
            tips.append(f"Add these missing skills: {', '.join(missing_skills[:5])}")
        if score < 60:
            tips.append("Tailor your resume summary to match the job description")
            tips.append("Use keywords directly from the job posting")
        if score < 80:
            tips.append("Quantify your achievements with numbers and percentages")
        return tips