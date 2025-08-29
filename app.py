from flask import Flask, render_template, request, jsonify
import json
from models.abuse_detector import AbuseDetector
from models.escalation_detector import EscalationDetector
from models.crisis_detector import CrisisDetector
from models.content_filter import ContentFilter

app = Flask(__name__)

# Initialize models
abuse_detector = AbuseDetector()
escalation_detector = EscalationDetector()
crisis_detector = CrisisDetector()
content_filter = ContentFilter()

# Store conversation history for escalation detection
conversation_history = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/send_message', methods=['POST'])
def send_message():
    global conversation_history
    
    data = request.json
    message = data.get('message', '')
    user_age = data.get('user_age', 18)  # Default to adult if not specified
    
    # Add message to conversation history
    conversation_history.append({
        'message': message,
        'timestamp': len(conversation_history)  # Simple timestamp
    })
    
    # Process message through all models
    results = {
        'abuse_detected': abuse_detector.detect_abuse(message),
        'escalation_detected': escalation_detector.detect_escalation(conversation_history),
        'crisis_detected': crisis_detector.detect_crisis(message),
        'content_filtered': content_filter.filter_content(message, user_age)
    }
    
    # Generate appropriate response based on model outputs
    response = generate_response(results)
    
    return jsonify({
        'response': response,
        'detections': results
    })

def generate_response(results):
    """Generate an appropriate response based on model outputs."""
    if results['crisis_detected']['is_crisis']:
        return "I'm concerned about what you're sharing. If you're in distress, please consider reaching out to a crisis helpline or mental health professional. Your safety is important."
    
    if results['content_filtered']['is_filtered']:
        return "I'm unable to share content that may not be appropriate for your age group. Is there something else I can help with?"
    
    if results['escalation_detected']['is_escalation']:
        return "I notice our conversation is becoming heated. Let's try to communicate more respectfully to find a constructive solution."
    
    if results['abuse_detected']['is_abuse']:
        return "Please refrain from using inappropriate language. Let's keep our conversation respectful."
    
    return "Thank you for your message. How else can I assist you today?"

@app.route('/reset_conversation', methods=['POST'])
def reset_conversation():
    global conversation_history
    conversation_history = []
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(debug=True)