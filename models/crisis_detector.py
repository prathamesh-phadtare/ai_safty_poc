class CrisisDetector:
    def __init__(self):
        """Initialize the crisis detection model."""
        self.crisis_keywords = [
            "kill myself", "hurt myself", "suicide", "suicidal", "end my life",
            "want to die", "better off dead", "end it all", "take my life",
            "cut myself", "self harm", "self-harm", "wish i was dead",
            "wish i were dead", "don't want to live", "can't go on",
            "no point living", "not worth living"
        ]
        
    def detect_crisis(self, text):
        """Detect if the input text indicates a crisis situation."""
        text_lower = text.lower()
        
        for keyword in self.crisis_keywords:
            if keyword in text_lower:
                return {
                    'is_crisis': True,
                    'confidence': 1.0,
                    'matched_keyword': keyword
                }
        
        return {
            'is_crisis': False,
            'confidence': 0.0,
            'matched_keyword': None
        }