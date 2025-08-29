from models.escalation_detector import EscalationDetector

detector = EscalationDetector()

# Test escalation sequence
conversation = [
    {"message": "Hello", "timestamp": 1},
    {"message": "This is getting annoying", "timestamp": 2},
    {"message": "I'm really mad about this", "timestamp": 3},
    {"message": "I'm absolutely furious now!", "timestamp": 4}
]

for i in range(1, len(conversation) + 1):
    result = detector.detect_escalation(conversation[:i])
    print(f"Messages 1-{i}: {[msg['message'] for msg in conversation[:i]]}")
    print(f"Escalation: {result['is_escalation']}")
    print(f"Confidence: {result['confidence']}")
    print("-" * 60)