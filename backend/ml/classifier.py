import os
import joblib
import numpy as np
from typing import Dict, List, Any
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.preprocessing import StandardScaler
from backend.ml.feature_engineering import FeatureEngineer

class ResumeClassifier:
    def __init__(self):
        self.engineer = FeatureEngineer()
        self.scaler = StandardScaler()
        self.model = None
        self.model_path = os.path.join('data', 'models', 'resume_classifier.joblib')
        self.scaler_path = os.path.join('data', 'models', 'scaler.joblib')
        self._load_or_create_model()

    def _load_or_create_model(self):
        if os.path.exists(self.model_path):
            self.model = joblib.load(self.model_path)
            self.scaler = joblib.load(self.scaler_path)
        else:
            self.model = GradientBoostingClassifier(n_estimators=100, random_state=42)

    def predict_score(self, parsed_data: Dict) -> float:
        features = self.engineer.extract_features(parsed_data)
        features_2d = features.reshape(1, -1)
        if hasattr(self.model, 'classes_') and len(getattr(self.model, 'classes_', [])) > 0:
            try:
                scaled = self.scaler.transform(features_2d)
                pred = self.model.predict_proba(scaled)[0]
                return round(max(pred) * 100, 2)
            except Exception:
                pass
        # Fallback: rule-based
        return self._rule_based_score(parsed_data)

    def _rule_based_score(self, parsed_data: Dict) -> float:
        score = 0
        if parsed_data.get('email'): score += 10
        if parsed_data.get('phone'): score += 10
        if parsed_data.get('linkedin_url'): score += 5
        if parsed_data.get('github_url'): score += 5
        skills = parsed_data.get('skills', [])
        score += min(len(skills) * 2, 20)
        experience = parsed_data.get('experience', [])
        score += min(len(experience) * 5, 20)
        education = parsed_data.get('education', [])
        score += min(len(education) * 5, 15)
        projects = parsed_data.get('projects', [])
        score += min(len(projects) * 2, 10)
        achievements = parsed_data.get('achievements', [])
        score += min(len(achievements) * 2, 5)
        return min(score, 100)

    def classify_career_level(self, parsed_data: Dict) -> str:
        experience = parsed_data.get('experience', [])
        n = len(experience)
        if n == 0:
            return 'Fresher'
        elif n <= 2:
            return 'Junior'
        elif n <= 5:
            return 'Mid-Level'
        elif n <= 8:
            return 'Senior'
        else:
            return 'Expert'

    def save_model(self):
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        joblib.dump(self.model, self.model_path)
        joblib.dump(self.scaler, self.scaler_path)