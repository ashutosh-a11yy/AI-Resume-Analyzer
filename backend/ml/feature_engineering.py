import re
import numpy as np
from typing import Dict, List, Any

class FeatureEngineer:
    def __init__(self):
        self.feature_names = []

    def extract_features(self, parsed_data: Dict) -> np.ndarray:
        features = []

        # Contact features
        features.append(1 if parsed_data.get('email') else 0)
        features.append(1 if parsed_data.get('phone') else 0)
        features.append(1 if parsed_data.get('linkedin_url') else 0)
        features.append(1 if parsed_data.get('github_url') else 0)

        # Skills features
        skills = parsed_data.get('skills', [])
        features.append(min(len(skills) / 20.0, 1.0))

        # Experience features
        experience = parsed_data.get('experience', [])
        features.append(min(len(experience) / 10.0, 1.0))

        # Education features
        education = parsed_data.get('education', [])
        features.append(min(len(education) / 3.0, 1.0))

        # Projects features
        projects = parsed_data.get('projects', [])
        features.append(min(len(projects) / 5.0, 1.0))

        # Certifications
        certs = parsed_data.get('certifications', [])
        features.append(min(len(certs) / 5.0, 1.0))

        # Achievements
        achievements = parsed_data.get('achievements', [])
        features.append(min(len(achievements) / 5.0, 1.0))

        # Text features
        raw_text = parsed_data.get('raw_text', '')
        word_count = len(raw_text.split())
        features.append(min(word_count / 1000.0, 1.0))

        # Quantified achievements
        quant_pattern = r'\d+\s*(%|\$|million|thousand|k)'
        quant_count = len(re.findall(quant_pattern, raw_text, re.IGNORECASE))
        features.append(min(quant_count / 10.0, 1.0))

        return np.array(features, dtype=np.float32)

    def get_feature_names(self) -> List[str]:
        return [
            'has_email', 'has_phone', 'has_linkedin', 'has_github',
            'skills_count_norm', 'experience_count_norm', 'education_count_norm',
            'projects_count_norm', 'certifications_count_norm', 'achievements_count_norm',
            'word_count_norm', 'quantified_achievements_norm'
        ]