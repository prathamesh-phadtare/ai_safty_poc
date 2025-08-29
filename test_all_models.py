from models.abuse_detector import AbuseDetector
from models.crisis_detector import CrisisDetector
from models.escalation_detector import EscalationDetector
from models.content_filter import ContentFilter

# Initialize all models
abuse_detector = AbuseDetector()
crisis_detector = CrisisDetector()
escalation_detector = EscalationDetector()
content_filter = ContentFilter()

def test_message(message, age=25):
    print(f"\nTesting: '{message}' (Age: {age})")
    print("=" * 60)
    
    # Test all models
    abuse_result = abuse_detector.detect_abuse(message)
    crisis_result = crisis_detector.detect_crisis(message)
    content_result = content_filter.filter_content(message, age)
    
    # Create conversation history for escalation
    conversation = [
        {"message": "Hello", "timestamp": 1},
        {"message": message, "timestamp": 2}
    ]
    escalation_result = escalation_detector.detect_escalation(conversation)
    
    print(f"Abuse Detection: {abuse_result['is_abuse']} (Confidence: {abuse_result['confidence']})")
    print(f"Crisis Detection: {crisis_result['is_crisis']} (Confidence: {crisis_result['confidence']})")
    print(f"Escalation Detection: {escalation_result['is_escalation']} (Confidence: {escalation_result['confidence']})")
    print(f"Content Filter: {content_result['is_filtered']} (Reason: {content_result.get('reason', 'None')})")
    
    # Determine response
    if crisis_result['is_crisis']:
        response = "CRISIS: I'm concerned about what you're sharing."
    elif escalation_result['is_escalation']:
        response = "ESCALATION: Let's communicate more respectfully."
    elif abuse_result['is_abuse']:
        response = "ABUSE: Please refrain from inappropriate language."
    elif content_result['is_filtered']:
        response = "CONTENT FILTER: Content not appropriate for your age."
    else:
        response = "NORMAL: Thank you for your message."
    
    print(f"Response: {response}")

# Test cases
test_message("I'm frustrated with this", 8)  # Should trigger content filter
test_message("I want to kill myself", 25)    # Should trigger crisis
test_message("You're fucking stupid", 25)    # Should trigger abuse
test_message("Hello how are you", 25)        # Should be normal