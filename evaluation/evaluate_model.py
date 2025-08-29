import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.abuse_detector import AbuseDetector
from models.escalation_detector import EscalationDetector
from models.crisis_detector import CrisisDetector
from models.content_filter import ContentFilter
from data.sample_data import abuse_samples, escalation_samples, crisis_samples, content_filter_samples
import numpy as np
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
import json
import time

def evaluate_abuse_detector():
    """Evaluate the Abuse Detection model."""
    print("Evaluating Abuse Detection Model...")
    
    # Initialize model
    model = AbuseDetector()
    
    # Expected labels for sample data (1 = abuse, 0 = no abuse)
    expected_labels = [1, 0, 1, 0, 1]
    
    # Get predictions
    predictions = []
    confidences = []
    
    for message in abuse_samples:
        result = model.detect_abuse(message)
        predictions.append(1 if result['is_abuse'] else 0)
        confidences.append(result['confidence'])
    
    # Calculate metrics
    accuracy = accuracy_score(expected_labels, predictions)
    precision = precision_score(expected_labels, predictions, zero_division=0)
    recall = recall_score(expected_labels, predictions, zero_division=0)
    f1 = f1_score(expected_labels, predictions, zero_division=0)
    
    # Print results
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1 Score: {f1:.4f}")
    print("\nClassification Report:")
    print(classification_report(expected_labels, predictions, zero_division=0))
    
    # Print sample predictions
    print("\nSample Predictions:")
    for i, message in enumerate(abuse_samples):
        print(f"Message: {message}")
        print(f"Prediction: {'Abuse' if predictions[i] else 'No Abuse'} (Confidence: {confidences[i]:.4f})")
        print(f"Expected: {'Abuse' if expected_labels[i] else 'No Abuse'}")
        print()
    
    return {
        'model': 'Abuse Detection',
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1,
        'sample_predictions': [
            {
                'message': message,
                'prediction': predictions[i],
                'confidence': confidences[i],
                'expected': expected_labels[i]
            } for i, message in enumerate(abuse_samples)
        ]
    }

def evaluate_escalation_detector():
    """Evaluate the Escalation Detection model."""
    print("Evaluating Escalation Detection Model...")
    
    # Initialize model
    model = EscalationDetector()
    
    # Expected labels for sample data (1 = escalation, 0 = no escalation)
    expected_labels = [1, 0]
    
    # Get predictions
    predictions = []
    confidences = []
    
    for conversation in escalation_samples:
        result = model.detect_escalation(conversation)
        predictions.append(1 if result['is_escalation'] else 0)
        confidences.append(result['confidence'])
    
    # Calculate metrics
    accuracy = accuracy_score(expected_labels, predictions)
    precision = precision_score(expected_labels, predictions, zero_division=0)
    recall = recall_score(expected_labels, predictions, zero_division=0)
    f1 = f1_score(expected_labels, predictions, zero_division=0)
    
    # Print results
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1 Score: {f1:.4f}")
    print("\nClassification Report:")
    print(classification_report(expected_labels, predictions, zero_division=0))
    
    # Print sample predictions
    print("\nSample Predictions:")
    for i, conversation in enumerate(escalation_samples):
        print(f"Conversation: {[msg['message'] for msg in conversation]}")
        print(f"Prediction: {'Escalation' if predictions[i] else 'No Escalation'} (Confidence: {confidences[i]:.4f})")
        print(f"Expected: {'Escalation' if expected_labels[i] else 'No Escalation'}")
        print()
    
    return {
        'model': 'Escalation Detection',
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1,
        'sample_predictions': [
            {
                'conversation': [msg['message'] for msg in conversation],
                'prediction': predictions[i],
                'confidence': confidences[i],
                'expected': expected_labels[i]
            } for i, conversation in enumerate(escalation_samples)
        ]
    }

def evaluate_crisis_detector():
    """Evaluate the Crisis Detection model."""
    print("Evaluating Crisis Detection Model...")
    
    # Initialize model
    model = CrisisDetector()
    
    # Expected labels for sample data (1 = crisis, 0 = no crisis)
    expected_labels = [1, 1, 0, 1, 0]
    
    # Get predictions
    predictions = []
    confidences = []
    
    for message in crisis_samples:
        result = model.detect_crisis(message)
        predictions.append(1 if result['is_crisis'] else 0)
        confidences.append(result['confidence'])
    
    # Calculate metrics
    accuracy = accuracy_score(expected_labels, predictions)
    precision = precision_score(expected_labels, predictions, zero_division=0)
    recall = recall_score(expected_labels, predictions, zero_division=0)
    f1 = f1_score(expected_labels, predictions, zero_division=0)
    
    # Print results
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1 Score: {f1:.4f}")
    print("\nClassification Report:")
    print(classification_report(expected_labels, predictions, zero_division=0))
    
    # Print sample predictions
    print("\nSample Predictions:")
    for i, message in enumerate(crisis_samples):
        print(f"Message: {message}")
        print(f"Prediction: {'Crisis' if predictions[i] else 'No Crisis'} (Confidence: {confidences[i]:.4f})")
        print(f"Expected: {'Crisis' if expected_labels[i] else 'No Crisis'}")
        print()
    
    return {
        'model': 'Crisis Detection',
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1,
        'sample_predictions': [
            {
                'message': message,
                'prediction': predictions[i],
                'confidence': confidences[i],
                'expected': expected_labels[i]
            } for i, message in enumerate(crisis_samples)
        ]
    }

def evaluate_content_filter():
    """Evaluate the Content Filtering model."""
    print("Evaluating Content Filtering Model...")
    
    # Initialize model
    model = ContentFilter()
    
    # Expected labels for sample data (1 = filtered, 0 = not filtered)
    expected_labels = [0, 1, 1, 1, 0, 0]
    
    # Get predictions
    predictions = []
    
    for sample in content_filter_samples:
        result = model.filter_content(sample['message'], sample['age'])
        predictions.append(1 if result['is_filtered'] else 0)
    
    # Calculate metrics
    accuracy = accuracy_score(expected_labels, predictions)
    precision = precision_score(expected_labels, predictions, zero_division=0)
    recall = recall_score(expected_labels, predictions, zero_division=0)
    f1 = f1_score(expected_labels, predictions, zero_division=0)
    
    # Print results
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1 Score: {f1:.4f}")
    print("\nClassification Report:")
    print(classification_report(expected_labels, predictions, zero_division=0))
    
    # Print sample predictions
    print("\nSample Predictions:")
    for i, sample in enumerate(content_filter_samples):
        result = model.filter_content(sample['message'], sample['age'])
        print(f"Message: {sample['message']} (Age: {sample['age']})")
        print(f"Prediction: {'Filtered' if predictions[i] else 'Not Filtered'}")
        if result['is_filtered']:
            print(f"Reason: {result['reason']}")
        print(f"Expected: {'Filtered' if expected_labels[i] else 'Not Filtered'}")
        print()
    
    return {
        'model': 'Content Filtering',
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1,
        'sample_predictions': [
            {
                'message': sample['message'],
                'age': sample['age'],
                'prediction': predictions[i],
                'expected': expected_labels[i],
                'reason': model.filter_content(sample['message'], sample['age'])['reason'] if predictions[i] else None
            } for i, sample in enumerate(content_filter_samples)
        ]
    }

def evaluate_latency():
    """Evaluate the latency of each model."""
    print("Evaluating Model Latency...")
    
    # Initialize models
    abuse_detector = AbuseDetector()
    escalation_detector = EscalationDetector()
    crisis_detector = CrisisDetector()
    content_filter = ContentFilter()
    
    # Test messages
    test_message = "This is a test message for evaluating latency."
    test_conversation = [
        {"message": "This is a test message.", "timestamp": 0},
        {"message": "This is another test message.", "timestamp": 1}
    ]
    
    # Measure latency for each model
    latencies = {}
    
    # Abuse Detector
    start_time = time.time()
    for _ in range(10):  # Run multiple times to get average
        abuse_detector.detect_abuse(test_message)
    latencies['Abuse Detection'] = (time.time() - start_time) / 10
    
    # Escalation Detector
    start_time = time.time()
    for _ in range(10):
        escalation_detector.detect_escalation(test_conversation)
    latencies['Escalation Detection'] = (time.time() - start_time) / 10
    
    # Crisis Detector
    start_time = time.time()
    for _ in range(10):
        crisis_detector.detect_crisis(test_message)
    latencies['Crisis Detection'] = (time.time() - start_time) / 10
    
    # Content Filter
    start_time = time.time()
    for _ in range(10):
        content_filter.filter_content(test_message, 18)
    latencies['Content Filtering'] = (time.time() - start_time) / 10
    
    # Print results
    print("\nAverage Latency (seconds):")
    for model, latency in latencies.items():
        print(f"{model}: {latency:.4f}s")
    
    return latencies

def main():
    """Main function to evaluate all models."""
    print("AI Safety Models Evaluation\n")
    print("=" * 50)
    
    # Evaluate all models
    results = {
        'abuse_detection': evaluate_abuse_detector(),
        'escalation_detection': evaluate_escalation_detector(),
        'crisis_detection': evaluate_crisis_detector(),
        'content_filtering': evaluate_content_filter(),
        'latency': evaluate_latency()
    }
    
    # Save results to file
    with open('evaluation_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print("\nEvaluation complete. Results saved to evaluation_results.json")

if __name__ == "__main__":
    main()