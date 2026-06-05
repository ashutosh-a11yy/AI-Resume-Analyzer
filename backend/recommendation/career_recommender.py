import numpy as np
from typing import List, Dict, Any


class CareerRecommender:
    def __init__(self):
        self.career_paths = self._load_career_paths()

    def _load_career_paths(self) -> Dict[str, Dict]:
        return {
            'Software Engineer': {
                'skills': ['Python', 'Java', 'C++', 'Algorithms', 'Data Structures', 'Git', 'SQL', 'Linux'],
                'description': 'Designs and develops software applications',
                'salary': '$95,000 - $150,000',
                'growth': '22%'
            },
            'Full Stack Developer': {
                'skills': ['JavaScript', 'React', 'Node.js', 'Python', 'Databases', 'HTML', 'CSS', 'API'],
                'description': 'Develops both frontend and backend web applications',
                'salary': '$90,000 - $140,000',
                'growth': '25%'
            },
            'Backend Developer': {
                'skills': ['Python', 'Java', 'Node.js', 'Databases', 'APIs', 'Microservices', 'SQL', 'Redis'],
                'description': 'Focuses on server-side application logic',
                'salary': '$95,000 - $155,000',
                'growth': '23%'
            },
            'Frontend Developer': {
                'skills': ['JavaScript', 'React', 'Vue.js', 'HTML', 'CSS', 'TypeScript', 'Webpack'],
                'description': 'Creates user-facing web applications',
                'salary': '$85,000 - $130,000',
                'growth': '24%'
            },
            'Data Analyst': {
                'skills': ['Python', 'SQL', 'Excel', 'Statistics', 'Tableau', 'Power BI', 'Pandas'],
                'description': 'Analyzes data to help businesses make decisions',
                'salary': '$70,000 - $110,000',
                'growth': '25%'
            },
            'Data Scientist': {
                'skills': ['Python', 'R', 'Machine Learning', 'Statistics', 'SQL', 'Deep Learning', 'TensorFlow'],
                'description': 'Builds predictive models and analyzes complex data',
                'salary': '$100,000 - $170,000',
                'growth': '35%'
            },
            'ML Engineer': {
                'skills': ['Python', 'TensorFlow', 'PyTorch', 'Machine Learning', 'MLOps', 'Docker', 'Kubernetes'],
                'description': 'Deploys machine learning models to production',
                'salary': '$120,000 - $200,000',
                'growth': '40%'
            },
            'AI Engineer': {
                'skills': ['Python', 'Deep Learning', 'NLP', 'Computer Vision', 'LLM', 'PyTorch', 'Transformers'],
                'description': 'Develops AI-powered applications and systems',
                'salary': '$130,000 - $220,000',
                'growth': '45%'
            },
            'Cloud Engineer': {
                'skills': ['AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'DevOps', 'Terraform'],
                'description': 'Manages cloud infrastructure and services',
                'salary': '$100,000 - $160,000',
                'growth': '28%'
            },
            'DevOps Engineer': {
                'skills': ['Linux', 'Docker', 'Kubernetes', 'CI/CD', 'AWS', 'Python', 'Jenkins'],
                'description': 'Automates software deployment and infrastructure',
                'salary': '$105,000 - $170,000',
                'growth': '30%'
            },
            'Cybersecurity Analyst': {
                'skills': ['Network Security', 'Python', 'Linux', 'Cloud Security', 'SIEM', 'Penetration Testing'],
                'description': 'Protects systems from cyber threats',
                'salary': '$90,000 - $150,000',
                'growth': '32%'
            },
            'Business Analyst': {
                'skills': ['SQL', 'Excel', 'Data Analysis', 'Communication', 'BPMN', 'Requirements Gathering'],
                'description': 'Analyzes business processes and requirements',
                'salary': '$75,000 - $120,000',
                'growth': '18%'
            }
        }

    def recommend_careers(self, skills: List[str], experience: List[Dict] = None) -> List[Dict[str, Any]]:
        if not skills:
            return []

        career_scores = []

        for career_name, career_data in self.career_paths.items():
            score = self._calculate_career_score(
                skills,
                career_data['skills']
            )

            experience_bonus = 0

            if experience:
                experience_bonus = min(len(experience) * 5, 15)

            final_score = min(score + experience_bonus, 100)

            career_scores.append({
                'career': career_name,
                'score': round(final_score, 2),
                'match_percentage': round(final_score, 2),
                'description': career_data['description'],
                'salary': career_data['salary'],
                'growth_rate': career_data['growth'],
                'matching_skills': self._get_matching_skills(
                    skills,
                    career_data['skills']
                ),
                'missing_skills': self._get_missing_skills(
                    skills,
                    career_data['skills']
                ),
                'difficulty': self._assess_difficulty(final_score)
            })

        career_scores.sort(
            key=lambda x: x['score'],
            reverse=True
        )

        return career_scores[:8]

    def _calculate_career_score(
        self,
        resume_skills: List[str],
        required_skills: List[str]
    ) -> float:

        if not required_skills:
            return 0.0

        resume_set = set(
            skill.lower() for skill in resume_skills
        )

        required_set = set(
            skill.lower() for skill in required_skills
        )

        matching = len(
            resume_set.intersection(required_set)
        )

        score = (
            matching / len(required_set)
        ) * 100

        return round(score, 2)

    def _get_matching_skills(
        self,
        resume_skills: List[str],
        required_skills: List[str]
    ) -> List[str]:

        resume_set = set(
            skill.lower() for skill in resume_skills
        )

        return [
            skill
            for skill in required_skills
            if skill.lower() in resume_set
        ]

    def _get_missing_skills(
        self,
        resume_skills: List[str],
        required_skills: List[str]
    ) -> List[str]:

        resume_set = set(
            skill.lower() for skill in resume_skills
        )

        return [
            skill
            for skill in required_skills
            if skill.lower() not in resume_set
        ]

    def _assess_difficulty(self, score: float) -> str:

        if score >= 80:
            return "Easy"

        elif score >= 60:
            return "Medium"

        return "Hard"