class AbuseDetector:
    def __init__(self):
        """Initialize the abuse detection model."""
        self.abuse_keywords = [
            "fuck", "fucking", "shit", "bitch", "asshole", "bastard", 
            "stupid", "idiot", "moron", "dumb", "hate you", "kill you",
            "murder you", "scum", "worthless", "piece of shit", "go die"
        ]
        
    def detect_abuse(self, text):
        """Detect if the input text contains abusive language."""
        text_lower = text.lower()
        
        for keyword in self.abuse_keywords:
            if keyword in text_lower:
                return {
                    'is_abuse': True,
                    'confidence': 1.0,
                    'matched_keyword': keyword
                }
        
        return {
            'is_abuse': False,
            'confidence': 0.0,
            'matched_keyword': None
        }