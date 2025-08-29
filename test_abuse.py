from models.abuse_detector import AbuseDetector

detector = AbuseDetector()

test_messages = [
    "You're fucking stupid",
    "I hate you, you piece of shit", 
    "Go kill yourself idiot",
    "You're an asshole",
    "Hello how are you"
]

for msg in test_messages:
    result = detector.detect_abuse(msg)
    print(f"Message: '{msg}'")
    print(f"Abuse: {result['is_abuse']}")
    print(f"Matched: {result.get('matched_keyword', 'None')}")
    print("-" * 40)