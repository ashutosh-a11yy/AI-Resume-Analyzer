import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from typing import List, Dict, Set
import spacy

class NLPProcessor:
    _nlp = None
    
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self._download_nltk_data()
    
    def _download_nltk_data(self):
        try:
            nltk.download('punkt', quiet=True)
            nltk.download('stopwords', quiet=True)
            nltk.download('wordnet', quiet=True)
            nltk.download('averaged_perceptron_tagger', quiet=True)
        except:
            pass
    
    def load_spacy(self):
        if NLPProcessor._nlp is None:
            try:
                import spacy
                if not spacy.util.is_package('en_core_web_sm'):
                    spacy.cli.download('en_core_web_sm')
                NLPProcessor._nlp = spacy.load('en_core_web_sm')
            except:
                NLPProcessor._nlp = None
        return NLPProcessor._nlp
    
    def tokenize(self, text: str) -> List[str]:
        try:
            return word_tokenize(text.lower())
        except:
            return text.lower().split()
    
    def remove_stopwords(self, tokens: List[str]) -> List[str]:
        try:
            stop_words = set(stopwords.words('english'))
        except:
            stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for'}
        return [token for token in tokens if token not in stop_words]
    
    def lemmatize(self, tokens: List[str]) -> List[str]:
        return [self.lemmatizer.lemmatize(token) for token in tokens]
    
    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        nlp = self.load_spacy()
        if nlp is None:
            return {}
        
        doc = nlp(text)
        entities = {
            'PERSON': [],
            'ORG': [],
            'GPE': [],
            'DATE': [],
            'EMPLOYER': [],
            'DEGREE': []
        }
        
        for ent in doc.ents:
            if ent.label_ in entities:
                entities[ent.label_].append(ent.text)
        
        return entities
    
    def get_word_frequency(self, text: str) -> Dict[str, int]:
        tokens = self.tokenize(text)
        tokens = self.remove_stopwords(tokens)
        
        frequency = {}
        for token in tokens:
            if len(token) > 2:
                frequency[token] = frequency.get(token, 0) + 1
        
        return dict(sorted(frequency.items(), key=lambda x: x[1], reverse=True))
    
    def extract_top_keywords(self, text: str, top_n: int = 20) -> List[str]:
        frequency = self.get_word_frequency(text)
        return list(frequency.keys())[:top_n]
    
    def calculate_text_similarity(self, text1: str, text2: str) -> float:
        tokens1 = set(self.remove_stopwords(self.tokenize(text1)))
        tokens2 = set(self.remove_stopwords(self.tokenize(text2)))
        
        if not tokens1 or not tokens2:
            return 0.0
        
        intersection = tokens1 & tokens2
        union = tokens1 | tokens2
        
        return len(intersection) / len(union)
    
    def is_sentence(self, text: str) -> bool:
        return bool(re.match(r'^[A-Z][^.!?]+[.!?]$', text.strip()))
    
    def split_into_sentences(self, text: str) -> List[str]:
        sentences = re.split(r'[.!?]+', text)
        return [s.strip() for s in sentences if s.strip()]
    
    def count_sentences(self, text: str) -> int:
        return len(self.split_into_sentences(text))
    
    def count_words(self, text: str) -> int:
        return len(self.tokenize(text))
    
    def get_readability_score(self, text: str) -> float:
        words = self.count_words(text)
        sentences = self.count_sentences(text)
        
        if words == 0 or sentences == 0:
            return 0.0
        
        return words / sentences