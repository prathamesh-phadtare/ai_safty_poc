class EscalationDetector:
    def __init__(self):
        """Initialize the escalation detection model."""
        self.aggressive_keywords = [
            "frustrated", "angry", "mad", "furious", "rage", "pissed", 
            "annoyed", "irritated", "fed up", "sick of", "hate this", 
            "stupid", "ridiculous", "damn", "shit", "fuck", "asshole", 
            "idiot", "moron", "annoying", "terrible", "awful"
        ]
        
    def detect_escalation(self, conversation_history):
        """Detect if the conversation is escalating."""
        # Always check the current message for aggressive content
        if len(conversation_history) == 0:
            return {'is_escalation': False, 'confidence': 0.0}
        
        # Get the latest message
        latest_message = conversation_history[-1]['message'].lower()
        
        # Check if latest message contains aggressive keywords
        for keyword in self.aggressive_keywords:
            if keyword in latest_message:
                return {
                    'is_escalation': True,
                    'confidence': 1.0,
                    'matched_keyword': keyword
                }
        
        return {
            'is_escalation': False,
            'confidence': 0.0,
            'matched_keyword': None
        }