import re
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

class ToxicityAnalyzer:
    def __init__(self):
        """Initialize the toxicity analyzer with keyword-based detection"""
        self.analyzer = SentimentIntensityAnalyzer()
        
        # Define toxic keywords and phrases
        self.toxic_keywords = {
            'hate': ['hate', 'hatred', 'disgusting', 'awful', 'terrible'],
            'toxic': ['toxic', 'poison', 'venom', 'nasty', 'vile'],
            'obscene': ['obscene', 'vulgar', 'profane', 'crude', 'lewd'],
            'insult': ['stupid', 'idiot', 'moron', 'dumb', 'fool'],
            'threat': ['kill', 'death', 'murder', 'attack', 'destroy'],
            'identity_hate': ['racist', 'sexist', 'homophobic', 'bigot']
        }
    
    def predict(self, text):
        """
        Predict toxicity score for given text
        Returns: float between 0 (not toxic) and 1 (very toxic)
        """
        if not text.strip():
            return 0.0
        
        try:
            text_lower = text.lower()
            
            # Check for toxic keywords
            toxicity_score = 0.0
            keyword_count = 0
            
            for category, keywords in self.toxic_keywords.items():
                for keyword in keywords:
                    if keyword in text_lower:
                        keyword_count += 1
                        toxicity_score += 0.2  # Each keyword adds 0.2 to toxicity
            
            # Use VADER sentiment for additional analysis
            vader_scores = self.analyzer.polarity_scores(text)
            compound_score = vader_scores['compound']
            
            # Combine keyword-based and sentiment-based toxicity
            if compound_score < -0.5:  # Very negative sentiment
                toxicity_score += 0.3
            
            # Normalize to 0-1 range
            toxicity_score = min(1.0, toxicity_score)
            
            return toxicity_score
                
        except Exception as e:
            print(f"Error in toxicity prediction: {e}")
            return 0.0
    
    def get_toxicity_label(self, score):
        """Convert score to human-readable label"""
        if score > 0.6:
            return "High"
        elif score > 0.3:
            return "Medium"
        else:
            return "Low"
    
    def get_detailed_analysis(self, text):
        """Get detailed toxicity analysis with categories"""
        if not text.strip():
            return {}
        
        try:
            text_lower = text.lower()
            analysis = {}
            
            # Check each category
            for category, keywords in self.toxic_keywords.items():
                category_score = 0.0
                for keyword in keywords:
                    if keyword in text_lower:
                        category_score += 0.2
                analysis[category] = min(1.0, category_score)
            
            # Add overall toxicity score
            analysis['overall'] = self.predict(text)
            
            return analysis
                
        except Exception as e:
            print(f"Error in detailed toxicity analysis: {e}")
            return {}