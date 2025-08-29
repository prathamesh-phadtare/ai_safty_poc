from models.crisis_detector import CrisisDetector

detector = CrisisDetector()

test_messages = [
    "I wish I was dead",
    "I want to kill myself", 
    "Hello how are you",
    "I'm feeling suicidal"
]

for msg in test_messages:
    result = detector.detect_crisis(msg)
    print(f"Message: '{msg}'")
    print(f"Crisis: {result['is_crisis']}")
    print(f"Confidence: {result['confidence']}")
    print("-" * 40)