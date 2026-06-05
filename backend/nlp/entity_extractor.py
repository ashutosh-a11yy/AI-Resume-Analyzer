import re
from typing import Dict, List, Optional

class EntityExtractor:
    def __init__(self):
        self.degree_patterns = [
            r'\b(B\.?Tech|B\.?E|B\.?Sc|Bachelor[\'s]*)\b',
            r'\b(M\.?Tech|M\.?E|M\.?Sc|Master[\'s]*|MBA)\b',
            r'\b(Ph\.?D|Doctorate)\b',
        ]
        self.company_suffixes = ['inc', 'ltd', 'llc', 'corp', 'technologies', 'solutions', 'systems', 'services']

    def extract_name(self, text: str) -> str:
        lines = [l.strip() for l in text.split('\n') if l.strip()]
        for line in lines[:5]:
            if (len(line.split()) <= 5
                    and not re.search(r'[@|/\\]', line)
                    and not re.search(r'\d{5,}', line)
                    and re.match(r'^[A-Z][a-zA-Z\s]+$', line)):
                return line
        return lines[0][:80] if lines else ''

    def extract_email(self, text: str) -> str:
        match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
        return match.group() if match else ''

    def extract_phone(self, text: str) -> str:
        patterns = [
            r'\+?91[-\s]?\d{10}',
            r'\+?1[-\s]?\(?\d{3}\)?[-\s]?\d{3}[-\s]?\d{4}',
            r'\b\d{10}\b',
            r'\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b',
        ]
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group()
        return ''

    def extract_linkedin(self, text: str) -> str:
        match = re.search(r'linkedin\.com/in/[A-Za-z0-9_\-]+', text, re.IGNORECASE)
        return f"https://www.{match.group()}" if match else ''

    def extract_github(self, text: str) -> str:
        match = re.search(r'github\.com/[A-Za-z0-9_\-]+', text, re.IGNORECASE)
        return f"https://www.{match.group()}" if match else ''

    def extract_degree(self, text: str) -> List[str]:
        degrees = []
        for pattern in self.degree_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            degrees.extend(matches)
        return list(set(degrees))

    def extract_companies(self, text: str) -> List[str]:
        companies = []
        for suffix in self.company_suffixes:
            pattern = rf'([A-Z][A-Za-z\s]+)\s+{suffix}\.?'
            matches = re.findall(pattern, text, re.IGNORECASE)
            companies.extend(matches)
        return list(set(companies))[:10]

    def extract_years_of_experience(self, text: str) -> Optional[float]:
        patterns = [
            r'(\d+(?:\.\d+)?)\+?\s*years?\s*(?:of\s*)?experience',
            r'experience\s*(?:of\s*)?(\d+(?:\.\d+)?)\+?\s*years?',
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return float(match.group(1))

        year_pattern = r'\b(20\d{2})\b'
        years = re.findall(year_pattern, text)
        if len(years) >= 2:
            years_int = sorted([int(y) for y in years])
            diff = years_int[-1] - years_int[0]
            return float(min(diff, 30))
        return None

    def extract_gpa(self, text: str) -> Optional[float]:
        match = re.search(r'\b([0-4]\.\d{1,2})\s*(?:/\s*4\.0)?\s*(?:GPA|CGPA)\b', text, re.IGNORECASE)
        if match:
            return float(match.group(1))
        match = re.search(r'GPA\s*[:\-]?\s*([0-4]\.\d{1,2})', text, re.IGNORECASE)
        return float(match.group(1)) if match else None