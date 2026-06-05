from typing import Dict, List, Any
from config.settings import Settings

class SkillGapAnalyzer:
    def __init__(self):
        self.career_skills = {
            'Software Engineer': ['Python', 'Java', 'C++', 'Data Structures', 'Algorithms', 'Git', 'SQL', 'Linux'],
            'Full Stack Developer': ['JavaScript', 'React', 'Node.js', 'HTML', 'CSS', 'Python', 'SQL', 'REST'],
            'Data Scientist': ['Python', 'R', 'Machine Learning', 'Statistics', 'SQL', 'TensorFlow', 'Pandas'],
            'ML Engineer': ['Python', 'TensorFlow', 'PyTorch', 'Docker', 'Kubernetes', 'MLOps', 'AWS'],
            'DevOps Engineer': ['Linux', 'Docker', 'Kubernetes', 'CI/CD', 'AWS', 'Python', 'Jenkins', 'Terraform'],
            'Data Analyst': ['Python', 'SQL', 'Excel', 'Tableau', 'Power BI', 'Statistics', 'Pandas'],
            'Cloud Engineer': ['AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Terraform', 'Linux'],
            'Frontend Developer': ['JavaScript', 'React', 'HTML', 'CSS', 'TypeScript', 'Vue.js', 'Webpack'],
            'Backend Developer': ['Python', 'Node.js', 'SQL', 'Redis', 'FastAPI', 'Microservices', 'Docker'],
            'Cybersecurity Analyst': ['Linux', 'Python', 'Network Security', 'SIEM', 'Penetration Testing', 'Cloud Security'],
        }

    def analyze_gap(self, current_skills: List[str], target_career: str) -> Dict[str, Any]:
        required = self.career_skills.get(target_career, [])
        if not required:
            return {'error': f'Career path "{target_career}" not found'}

        current_lower = set(s.lower() for s in current_skills)
        required_lower = {s: s.lower() for s in required}

        matching = [s for s, sl in required_lower.items() if sl in current_lower]
        missing = [s for s, sl in required_lower.items() if sl not in current_lower]

        match_pct = round(len(matching) / len(required) * 100, 2) if required else 0

        priority_missing = missing[:5]
        learning_time = self._estimate_learning_time(missing)
        resources = self._get_learning_resources(missing[:5])

        return {
            'target_career': target_career,
            'current_skills': current_skills,
            'required_skills': required,
            'matching_skills': matching,
            'missing_skills': missing,
            'priority_skills': priority_missing,
            'match_percentage': match_pct,
            'readiness_level': self._get_readiness_level(match_pct),
            'estimated_learning_time': learning_time,
            'learning_resources': resources,
            'roadmap': self._generate_roadmap(missing, target_career)
        }

    def _estimate_learning_time(self, missing_skills: List[str]) -> str:
        months = len(missing_skills) * 1.5
        if months <= 2: return '1-2 months'
        elif months <= 4: return '3-4 months'
        elif months <= 6: return '4-6 months'
        else: return '6-12 months'

    def _get_readiness_level(self, match_pct: float) -> str:
        if match_pct >= 80: return '🟢 Ready to Apply'
        elif match_pct >= 60: return '🟡 Almost Ready'
        elif match_pct >= 40: return '🟠 Needs Improvement'
        else: return '🔴 Significant Gap'

    def _get_learning_resources(self, skills: List[str]) -> Dict[str, List[str]]:
        resource_map = {
            'Python': ['docs.python.org', 'Real Python', 'Python Crash Course (book)'],
            'React': ['react.dev', 'Scrimba React Course', 'Full Stack Open'],
            'SQL': ['SQLZoo', 'Mode Analytics SQL Tutorial', 'LeetCode SQL'],
            'Docker': ['docs.docker.com', 'Docker & Kubernetes: The Practical Guide (Udemy)'],
            'AWS': ['AWS Skill Builder', 'A Cloud Guru', 'AWS Documentation'],
            'Machine Learning': ['fast.ai', 'Coursera ML Specialization', 'Hands-On ML (book)'],
        }
        resources = {}
        for skill in skills:
            for key, links in resource_map.items():
                if key.lower() in skill.lower():
                    resources[skill] = links
                    break
            if skill not in resources:
                resources[skill] = [f'Search "{skill} tutorial" on YouTube, Udemy, or Coursera']
        return resources

    def _generate_roadmap(self, missing_skills: List[str], career: str) -> List[Dict]:
        roadmap = []
        for i, skill in enumerate(missing_skills[:6]):
            roadmap.append({
                'step': i + 1,
                'skill': skill,
                'phase': f'Phase {(i // 2) + 1}',
                'duration': '3-4 weeks',
                'priority': 'High' if i < 2 else ('Medium' if i < 4 else 'Low')
            })
        return roadmap