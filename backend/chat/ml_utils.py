import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'ml'))

from sentiment_model import SentimentAnalyzer
from toxicity_model import ToxicityAnalyzer

# Initialize ML models
sentiment_analyzer = SentimentAnalyzer()
toxicity_analyzer = ToxicityAnalyzer()

def analyze_message(message):
    """
    Analyze a message for sentiment and toxicity
    Returns: (toxicity_score, sentiment_score)
    """
    try:
        # Analyze toxicity
        toxicity_score = toxicity_analyzer.predict(message)
        
        # Analyze sentiment
        sentiment_score = sentiment_analyzer.predict(message)
        
        return toxicity_score, sentiment_score
    except Exception as e:
        print(f"Error analyzing message: {e}")
        return 0.0, 0.0