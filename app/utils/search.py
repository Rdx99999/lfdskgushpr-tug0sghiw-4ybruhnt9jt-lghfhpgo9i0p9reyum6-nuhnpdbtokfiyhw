
import re
from typing import List, Dict, Any, Tuple
from difflib import SequenceMatcher
import unicodedata

class AdvancedSearch:
    def __init__(self):
        self.weights = {
            'exact_match': 100,
            'starts_with': 80,
            'contains': 60,
            'fuzzy_match': 40,
            'phonetic_match': 30
        }
    
    def normalize_text(self, text: str) -> str:
        """Normalize text for better matching"""
        if not text:
            return ""
        
        # Convert to lowercase and remove accents
        text = unicodedata.normalize('NFD', text.lower())
        text = ''.join(c for c in text if unicodedata.category(c) != 'Mn')
        
        # Remove special characters but keep spaces and alphanumeric
        text = re.sub(r'[^\w\s]', '', text)
        
        # Normalize whitespace
        text = ' '.join(text.split())
        
        return text
    
    def calculate_fuzzy_score(self, query: str, target: str) -> float:
        """Calculate fuzzy matching score using sequence matcher"""
        if not query or not target:
            return 0.0
        
        # Normalize both strings
        norm_query = self.normalize_text(query)
        norm_target = self.normalize_text(target)
        
        # Calculate similarity ratio
        similarity = SequenceMatcher(None, norm_query, norm_target).ratio()
        
        return similarity * 100
    
    def get_search_score(self, query: str, target: str) -> Tuple[float, str]:
        """Get comprehensive search score with match type"""
        if not query or not target:
            return 0.0, "no_match"
        
        norm_query = self.normalize_text(query)
        norm_target = self.normalize_text(target)
        
        # Exact match
        if norm_query == norm_target:
            return self.weights['exact_match'], "exact_match"
        
        # Starts with match
        if norm_target.startswith(norm_query):
            return self.weights['starts_with'], "starts_with"
        
        # Contains match
        if norm_query in norm_target:
            return self.weights['contains'], "contains"
        
        # Fuzzy match with minimum threshold
        fuzzy_score = self.calculate_fuzzy_score(norm_query, norm_target)
        if fuzzy_score >= 60:  # 60% similarity threshold
            return fuzzy_score * (self.weights['fuzzy_match'] / 100), "fuzzy_match"
        
        # Phonetic/partial word matching
        query_words = norm_query.split()
        target_words = norm_target.split()
        
        word_matches = 0
        total_words = len(query_words)
        
        for query_word in query_words:
            for target_word in target_words:
                if query_word in target_word or target_word.startswith(query_word):
                    word_matches += 1
                    break
                elif self.calculate_fuzzy_score(query_word, target_word) >= 70:
                    word_matches += 0.8
                    break
        
        if word_matches > 0:
            word_score = (word_matches / total_words) * self.weights['phonetic_match']
            return word_score, "phonetic_match"
        
        return 0.0, "no_match"
    
    def search_in_field(self, query: str, field_value: Any) -> Tuple[float, str]:
        """Search in a specific field with type handling"""
        if isinstance(field_value, str):
            return self.get_search_score(query, field_value)
        elif isinstance(field_value, list):
            max_score = 0.0
            best_match_type = "no_match"
            for item in field_value:
                score, match_type = self.get_search_score(query, str(item))
                if score > max_score:
                    max_score = score
                    best_match_type = match_type
            return max_score, best_match_type
        elif isinstance(field_value, dict):
            max_score = 0.0
            best_match_type = "no_match"
            for value in field_value.values():
                score, match_type = self.search_in_field(query, value)
                if score > max_score:
                    max_score = score
                    best_match_type = match_type
            return max_score, best_match_type
        else:
            return self.get_search_score(query, str(field_value))
    
    def calculate_anime_relevance(self, query: str, anime: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate comprehensive relevance score for an anime"""
        total_score = 0.0
        match_details = {}
        
        # Define field weights
        field_weights = {
            'title.english': 3.0,
            'title.japanese': 2.5,
            'description': 1.5,
            'genres': 2.0,
            'tags': 1.0,
            'type': 0.5,
            'status': 0.3
        }
        
        # Search in each field
        for field_path, weight in field_weights.items():
            field_value = self.get_nested_field(anime, field_path)
            if field_value:
                score, match_type = self.search_in_field(query, field_value)
                weighted_score = score * weight
                total_score += weighted_score
                
                if score > 0:
                    match_details[field_path] = {
                        'score': score,
                        'weighted_score': weighted_score,
                        'match_type': match_type
                    }
        
        # Boost score for popular anime (using rating as popularity indicator)
        if anime.get('rating', 0) > 8.0:
            total_score *= 1.1
        elif anime.get('rating', 0) > 7.0:
            total_score *= 1.05
        
        return {
            'total_score': total_score,
            'match_details': match_details,
            'anime': anime
        }
    
    def get_nested_field(self, obj: Dict[str, Any], field_path: str) -> Any:
        """Get nested field value using dot notation"""
        keys = field_path.split('.')
        value = obj
        
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return None
        
        return value
    
    def extract_search_terms(self, query: str) -> List[str]:
        """Extract and normalize search terms from query"""
        normalized = self.normalize_text(query)
        terms = normalized.split()
        
        # Remove common stop words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
        terms = [term for term in terms if term not in stop_words and len(term) > 1]
        
        return terms

# Global search instance
search_engine = AdvancedSearch()
