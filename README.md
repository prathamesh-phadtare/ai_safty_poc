# AI Safety Models POC

This repository contains a Proof of Concept (POC) for a suite of AI Safety Models aimed at enhancing user safety in a conversational AI platform.

## Features

- Abuse Language Detection: Real-time identification of harmful, threatening, or inappropriate content.
- Escalation Pattern Recognition: Detection of conversations becoming emotionally dangerous.
- Crisis Intervention: Recognition of severe emotional distress or self-harm indicators.
- Content Filtering: Age-appropriate content filtering for guardian-supervised accounts.

## Setup

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Download spaCy model: `python -m spacy download en_core_web_sm`
4. Run the application: `python app.py`
5. Open your browser and go to `http://localhost:5000`

## Usage

The application provides a simple chat interface where you can test the AI Safety Models. The system will analyze your messages in real-time and provide appropriate responses or alerts based on the detected safety issues.

## Model Evaluation

To evaluate the models, run: