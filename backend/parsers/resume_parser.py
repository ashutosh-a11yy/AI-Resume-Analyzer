import re
import os
import sys
from typing import Dict, List, Any
from backend.parsers.pdf_parser import PDFParser
from backend.parsers.docx_parser import DOCXParser

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from config.settings import Settings

class ResumeParser:
    def __init__(self):
        self.pdf_parser = PDFParser()
        self.docx_parser = DOCXParser()
        self._init_nltk()
    
    def _init_nltk(self):
        try:
            import nltk
            nltk.download('punkt', quiet=True)
            nltk.download('averaged_perceptron_tagger', quiet=True)
            nltk.download('stopwords', quiet=True)
            nltk.download('wordnet', quiet=True)
        except:
            pass
    
    def parse_resume(self, file_path: str, file_type: str = 'pdf') -> Dict[str, Any]:
        if file_type == 'pdf':
            text = self.pdf_parser.extract_text(file_path)
        elif file_type == 'docx':
            text = self.docx_parser.extract_text(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_type}")
        
        return self.extract_information(text)
    
    def extract_information(self, text: str) -> Dict[str, Any]:
        parsed_data = {
            'name': self._extract_name(text),
            'email': self._extract_email(text),
            'phone': self._extract_phone(text),
            'linkedin_url': self._extract_linkedin(text),
            'github_url': self._extract_github(text),
            'portfolio_url': self._extract_portfolio(text),
            'summary': self._extract_summary(text),
            'skills': self._extract_skills(text),
            'education': self._extract_education(text),
            'experience': self._extract_experience(text),
            'projects': self._extract_projects(text),
            'certifications': self._extract_certifications(text),
            'achievements': self._extract_achievements(text),
            'publications': self._extract_publications(text),
            'raw_text': text
        }
        return parsed_data
    
    def _extract_email(self, text: str) -> str:
        pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(pattern, text)
        return emails[0] if emails else ''
    
    def _extract_phone(self, text: str) -> str:
        pattern = r'\b(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)?\d{3}[-.\s]?\d{4}\b'
        phones = re.findall(pattern, text)
        return phones[0] if phones else ''
    
    def _extract_name(self, text: str) -> str:
        lines = text.split('\n')
        if lines:
            return lines[0].strip()[:100]
        return ''
    
    def _extract_linkedin(self, text: str) -> str:
        pattern = r'linkedin\.com/in/[A-Za-z0-9_-]+'
        match = re.search(pattern, text, re.IGNORECASE)
        return f"https://{match.group()}" if match else ''
    
    def _extract_github(self, text: str) -> str:
        pattern = r'github\.com/[A-Za-z0-9_-]+'
        match = re.search(pattern, text, re.IGNORECASE)
        return f"https://{match.group()}" if match else ''
    
    def _extract_portfolio(self, text: str) -> str:
        pattern = r'https?://[^\s<>\"]+(?:portfolio|website|personal)[^\s<>\"]*'
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group() if match else ''
    
    def _extract_summary(self, text: str) -> str:
        summary_patterns = [
            r'(?:summary|profile|about|objective)[:\s]+([^.]+(?:\.[^*.]+)*)',
            r'^([A-Z][^.]+(?:\.[^*.]+){1,3})',
        ]
        for pattern in summary_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
            if match:
                return match.group(1).strip()[:500]
        return text[:500]
    
    def _extract_skills(self, text: str) -> List[str]:
        all_skills = []
        for category, skills in Settings.SKILL_CATEGORIES.items():
            for skill in skills:
                if re.search(r'\b' + re.escape(skill) + r'\b', text, re.IGNORECASE):
                    all_skills.append(skill)
        
        skill_pattern = r'\b(?:skill[s]?\s*[:\s]*)?([A-Za-z][A-Za-z0-9+\s]{2,30})\b'
        matches = re.findall(skill_pattern, text)
        for match in matches:
            if match not in all_skills and len(match) > 2:
                all_skills.append(match.strip())
        
        return list(set(all_skills))[:50]
    
    def _extract_education(self, text: str) -> List[Dict]:
        education = []
        edu_patterns = [
            r'(Bachelor|Master|PhD|MS|BS|BA|MA)[^.\n]{0,100}',
            r'(University|College|Institute)[^.\n]{0,100}',
        ]
        for pattern in edu_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if match not in education:
                    education.append({'degree': match.strip()})
        return education[:10]
    
    def _extract_experience(self, text: str) -> List[Dict]:
        experience = []
        exp_keywords = ['engineer', 'developer', 'manager', 'analyst', 'designer', 'scientist', 'specialist']
        
        lines = text.split('\n')
        current_exp = {}
        for line in lines:
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in exp_keywords):
                if current_exp:
                    experience.append(current_exp)
                current_exp = {'position': line.strip()[:100], 'duration': '', 'description': ''}
            elif re.search(r'\d{4}\s*[-–]\s*\d{4}|present|current', line):
                current_exp['duration'] = line.strip()
            elif current_exp and line.strip():
                current_exp['description'] = current_exp.get('description', '') + ' ' + line.strip()
        
        if current_exp:
            experience.append(current_exp)
        
        return experience[:20]
    
    def _extract_projects(self, text: str) -> List[Dict]:
        projects = []
        project_pattern = r'(?:project[s]?\s*[:\s]*)?([A-Z][^.\n]{5,100})'
        matches = re.findall(project_pattern, text)
        for match in matches[:10]:
            projects.append({'name': match.strip(), 'description': ''})
        return projects
    
    def _extract_certifications(self, text: str) -> List[str]:
        cert_patterns = [
            r'(AWS|Azure|Google|Cisco|Oracle|IBM|CompTIA| PMI)[^.\n]{0,80}',
            r'(Certified|Certification|Cert)[^.\n]{0,80}',
        ]
        certs = []
        for pattern in cert_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            certs.extend(matches)
        return list(set([c.strip() for c in certs]))[:15]
    
    def _extract_achievements(self, text: str) -> List[str]:
        achievement_verbs = ['achieved', 'increased', 'decreased', 'improved', 'reduced', 'optimized', 'exceeded']
        achievements = []
        
        sentences = re.split(r'[.!?]+', text)
        for sentence in sentences:
            if any(verb in sentence.lower() for verb in achievement_verbs):
                if re.search(r'\d+%|\d+\s*(million|thousand|\$)', sentence):
                    achievements.append(sentence.strip()[:200])
        
        return achievements[:10]
    
    def _extract_publications(self, text: str) -> List[str]:
        pub_patterns = [
            r'(?:published|publication)[^.\n]{0,150}',
            r'[A-Z][a-z]+\s+[A-Z]\.?\s+\(?\d{4}\)?\s*[-–]?\s*[^.\n]{0,150}',
        ]
        publications = []
        for pattern in pub_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            publications.extend(matches)
        return list(set([p.strip() for p in publications]))[:10]