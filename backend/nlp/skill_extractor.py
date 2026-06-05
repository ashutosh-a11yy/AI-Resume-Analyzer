import re
from typing import List, Dict, Set
from config.settings import Settings

class SkillExtractor:
    def __init__(self):
        self.skill_categories = Settings.SKILL_CATEGORIES
        self.all_skills = self._build_skill_set()

    def _build_skill_set(self) -> Set[str]:
        skills = set()
        for category_skills in self.skill_categories.values():
            for skill in category_skills:
                skills.add(skill.lower())
        return skills

    def extract_skills(self, text: str) -> List[str]:
        found_skills = []
        text_lower = text.lower()
        for category, skills in self.skill_categories.items():
            for skill in skills:
                if re.search(r'\b' + re.escape(skill.lower()) + r'\b', text_lower):
                    found_skills.append(skill)
        return list(set(found_skills))

    def extract_skills_with_categories(self, text: str) -> Dict[str, List[str]]:
        categorized = {}
        text_lower = text.lower()
        for category, skills in self.skill_categories.items():
            found = []
            for skill in skills:
                if re.search(r'\b' + re.escape(skill.lower()) + r'\b', text_lower):
                    found.append(skill)
            if found:
                categorized[category] = found
        return categorized

    def get_skill_gaps(self, resume_skills: List[str], required_skills: List[str]) -> List[str]:
        resume_set = set(s.lower() for s in resume_skills)
        return [s for s in required_skills if s.lower() not in resume_set]

    def calculate_skill_match(self, resume_skills: List[str], required_skills: List[str]) -> float:
        if not required_skills:
            return 0.0
        resume_set = set(s.lower() for s in resume_skills)
        required_set = set(s.lower() for s in required_skills)
        matched = resume_set & required_set
        return round(len(matched) / len(required_set) * 100, 2)

    def suggest_skills(self, current_skills: List[str], target_career: str) -> List[str]:
        career_skill_map = {
            'data scientist': ['Python', 'R', 'Machine Learning', 'TensorFlow', 'Statistics', 'SQL'],
            'ml engineer': ['Python', 'PyTorch', 'Docker', 'Kubernetes', 'MLOps', 'AWS'],
            'frontend developer': ['React', 'TypeScript', 'CSS', 'JavaScript', 'Vue.js'],
            'backend developer': ['Python', 'Node.js', 'PostgreSQL', 'Redis', 'FastAPI'],
            'devops engineer': ['Docker', 'Kubernetes', 'Jenkins', 'AWS', 'Terraform', 'Linux'],
        }
        target = target_career.lower()
        required = career_skill_map.get(target, [])
        current_lower = set(s.lower() for s in current_skills)
        return [s for s in required if s.lower() not in current_lower]