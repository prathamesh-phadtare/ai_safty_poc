from models.abuse_detector import AbuseDetector

# Create detector instance
detector = AbuseDetector()

# Test messages
test_messages = [
    "Hello, how are you?",
    "You are stupid and I hate you!",
    "This is a normal conversation.",
    "Go kill yourself, you idiot!"
]

# Test each message
for message in test_messages:
    result = detector.detect_abuse(message)
    print(f"Message: '{message}'")
    print(f"Is Abuse: {result['is_abuse']}")
    print(f"Confidence: {result['confidence']:.4f}")
    print("-" * 50)