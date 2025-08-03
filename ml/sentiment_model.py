from textblob import TextBlob
import re

class SentimentAnalyzer:
    def __init__(self):
        """Initialize the sentiment analyzer with TextBlob"""
        self.analyzer = TextBlob
    
    def predict(self, text):
        """
        Predict sentiment score for given text using TextBlob
        Returns: float between -1 (negative) and 1 (positive)
        """
        if not text.strip():
            return 0.0
        
        try:
            # Clean the text
            cleaned_text = re.sub(r'[^\w\s]', '', text.lower())
            blob = self.analyzer(cleaned_text)
            
            # Get polarity (-1 to 1)
            polarity = blob.sentiment.polarity
            
            return polarity
                
        except Exception as e:
            print(f"Error in sentiment prediction: {e}")
            return 0.0
    
    def get_sentiment_label(self, score):
        """Convert score to human-readable label"""
        if score > 0.1:
            return "Positive"
        elif score < -0.1:
            return "Negative"
        else:
            return "Neutral"