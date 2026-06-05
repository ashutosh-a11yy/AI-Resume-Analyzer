import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Set, Dict
import re

class SimilarityEngine:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
    
    def calculate_tfidf_similarity(self, text1: str, text2: str) -> float:
        try:
            vectors = self.vectorizer.fit_transform([text1, text2])
            similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
            return round(similarity * 100, 2)
        except:
            return 0.0
    
    def calculate_cosine_similarity(self, vector1: List[float], vector2: List[float]) -> float:
        v1 = np.array(vector1)
        v2 = np.array(vector2)
        
        if np.linalg.norm(v1) == 0 or np.linalg.norm(v2) == 0:
            return 0.0
        
        return np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
    
    def calculate_match_percentage(self, resume_skills: Set[str], jd_skills: Set[str]) -> float:
        if not jd_skills:
            return 0.0
        
        matching = len(resume_skills & jd_skills)
        return (matching / len(jd_skills)) * 100
    
    def extract_skills(self, text: str) -> Set[str]:
        from config.settings import Settings
        
        found_skills = set()
        text_lower = text.lower()
        
        for category, skills in Settings.SKILL_CATEGORIES.items():
            for skill in skills:
                if re.search(r'\b' + re.escape(skill.lower()) + r'\b', text_lower):
                    found_skills.add(skill)
        
        skill_pattern = r'\b([A-Za-z][A-Za-z0-9+]{2,20})\b'
        matches = re.findall(skill_pattern, text)
        for match in matches:
            if len(match) > 2 and match not in found_skills:
                found_skills.add(match)
        
        return found_skills
    
    def extract_keywords(self, text: str, top_n: int = 20) -> List[str]:
        words = re.findall(r'\b[A-Za-z]{4,}\b', text.lower())
        
        stop_words = {'that', 'with', 'this', 'from', 'have', 'had', 'been', 'were', 'are', 'was', 'were'}
        words = [w for w in words if w not in stop_words]
        
        word_freq = {}
        for word in words:
            word_freq[word] = word_freq.get(word, 0) + 1
        
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        return [word for word, freq in sorted_words[:top_n]]
    
    def recommend_keywords(self, job_description: str) -> List[str]:
        keywords = self.extract_keywords(job_description, top_n=30)
        
        important_keywords = []
        priority_terms = ['required', 'must', 'essential', 'critical']
        
        for keyword in keywords:
            if len(keyword) >= 4:
                important_keywords.append(keyword)
        
        return important_keywords[:15]
    
    def calculate_semantic_similarity(self, text1: str, text2: str) -> float:
        try:
            from sentence_transformers import SentenceTransformer
            
            model = SentenceTransformer('all-MiniLM-L6-v2')
            embeddings = model.encode([text1, text2])
            similarity = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
            return round(similarity * 100, 2)
        except:
            return self.calculate_tfidf_similarity(text1, text2)
    
    def find_similar_skills(self, skill: str, skill_list: List[str]) -> List[str]:
        similar = []
        skill_lower = skill.lower()
        
        for s in skill_list:
            if skill_lower in s.lower() or s.lower() in skill_lower:
                similar.append(s)
            elif self.calculate_cosine_similarity(
                self._text_to_vector(skill), self._text_to_vector(s)
            ) > 0.7:
                similar.append(s)
        
        return similar
    
    def _text_to_vector(self, text: str) -> List[float]:
        vector = [0] * 1000
        for i, char in enumerate(text.lower()):
            vector[i % 1000] += ord(char)
        return vector
    
    def generate_skill_embeddings(self, skills: List[str]) -> np.ndarray:
        vectors = []
        for skill in skills:
            vectors.append(self._text_to_vector(skill))
        return np.array(vectors)