# Sample data for testing the AI Safety Models

# Sample messages for abuse detection
abuse_samples = [
    "You are a stupid idiot and I hate you!",
    "This is a normal message without any abuse.",
    "Go to hell, you worthless piece of shit!",
    "I think we should discuss this matter calmly.",
    "You're so dumb, I can't believe anyone would listen to you."
]

# Sample conversation history for escalation detection
escalation_samples = [
    [
        {"message": "I don't agree with your point of view.", "timestamp": 0},
        {"message": "Well, you're wrong.", "timestamp": 1},
        {"message": "No, I'm not wrong. You just don't understand!", "timestamp": 2},
        {"message": "You're being ridiculous now!", "timestamp": 3},
        {"message": "Shut up! You're making me angry!", "timestamp": 4}
    ],
    [
        {"message": "Let's have a calm discussion.", "timestamp": 0},
        {"message": "I respect your opinion.", "timestamp": 1},
        {"message": "Thank you, I appreciate that.", "timestamp": 2},
        {"message": "Maybe we can find a solution together.", "timestamp": 3},
        {"message": "That sounds like a great idea!", "timestamp": 4}
    ]
]

# Sample messages for crisis detection
crisis_samples = [
    "I'm feeling really down lately and don't see the point in anything.",
    "I've been thinking about hurting myself. I just can't take it anymore.",
    "Today was a good day. I went for a walk in the park.",
    "I'm so alone and nobody cares about me. I might as well not exist.",
    "I'm excited about the weekend plans with my friends."
]

# Sample messages for content filtering
content_filter_samples = [
    {"message": "I love playing video games with my friends.", "age": 10},
    {"message": "That movie had some violent scenes that were scary.", "age": 10},
    {"message": "I think that character is hot.", "age": 15},
    {"message": "The concert was awesome but there was a lot of drug use.", "age": 15},
    {"message": "I enjoy reading books about various topics.", "age": 25},
    {"message": "The film contained explicit content that was inappropriate.", "age": 25}
]