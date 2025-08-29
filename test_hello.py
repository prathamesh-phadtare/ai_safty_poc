from models.escalation_detector import EscalationDetector

detector = EscalationDetector()

# Test with hello
conversation = [
    {"message": "Hello", "timestamp": 1},
    {"message": "Hello there", "timestamp": 2}
]

result = detector.detect_escalation(conversation)
print(f"Message: 'Hello'")
print(f"Escalation: {result['is_escalation']}")
print(f"Confidence: {result['confidence']}")

# Test with actual aggressive message
conversation2 = [
    {"message": "Hello", "timestamp": 1},
    {"message": "I'm really frustrated", "timestamp": 2}
]

result2 = detector.detect_escalation(conversation2)
print(f"\nMessage: 'I'm really frustrated'")
print(f"Escalation: {result2['is_escalation']}")
print(f"Confidence: {result2['confidence']}")