from models.crisis_detector import CrisisDetector
from models.abuse_detector import AbuseDetector

# Test crisis detector
crisis_detector = CrisisDetector()
abuse_detector = AbuseDetector()

message = "I wish I was dead"

crisis_result = crisis_detector.detect_crisis(message)
abuse_result = abuse_detector.detect_abuse(message)

print(f"Message: '{message}'")
print(f"Crisis detected: {crisis_result}")
print(f"Abuse detected: {abuse_result}")

# Test the response logic
def generate_response(results):
    if results['crisis_detected']['is_crisis']:
        return "CRISIS RESPONSE: I'm concerned about what you're sharing."
    if results['abuse_detected']['is_abuse']:
        return "ABUSE RESPONSE: Please refrain from inappropriate language."
    return "NORMAL RESPONSE: Thank you for your message."

results = {
    'crisis_detected': crisis_result,
    'abuse_detected': abuse_result,
    'escalation_detected': {'is_escalation': False},
    'content_filtered': {'is_filtered': False}
}

response = generate_response(results)
print(f"Response: {response}")