import re
from typing import Dict, List

class TextExtractor:
    @staticmethod
    def clean_text(text: str) -> str:
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'[^\x00-\x7F]+', ' ', text)
        return text.strip()

    @staticmethod
    def extract_sections(text: str) -> Dict[str, str]:
        sections = {}
        section_headers = [
            'summary', 'objective', 'experience', 'education',
            'skills', 'projects', 'certifications', 'achievements',
            'publications', 'awards', 'languages', 'interests'
        ]
        pattern = r'(?i)(' + '|'.join(section_headers) + r')[:\s]*\n'
        parts = re.split(pattern, text)
        current_section = 'header'
        for i, part in enumerate(parts):
            if part.strip().lower() in section_headers:
                current_section = part.strip().lower()
            else:
                sections[current_section] = sections.get(current_section, '') + part
        return sections

    @staticmethod
    def extract_urls(text: str) -> List[str]:
        pattern = r'https?://[^\s<>\"{}|\\^`\[\]]+'
        return re.findall(pattern, text)

    @staticmethod
    def extract_dates(text: str) -> List[str]:
        patterns = [
            r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{4}\b',
            r'\b\d{1,2}/\d{4}\b',
            r'\b\d{4}\s*[-–]\s*(?:\d{4}|Present|Current)\b'
        ]
        dates = []
        for pattern in patterns:
            dates.extend(re.findall(pattern, text, re.IGNORECASE))
        return dates

    @staticmethod
    def count_pages(text: str) -> int:
        words = len(text.split())
        return max(1, words // 400)

    @staticmethod
    def extract_numbers(text: str) -> List[str]:
        pattern = r'\b\d+(?:\.\d+)?(?:%|\$|k|K|million|billion)?\b'
        return re.findall(pattern, text)