from models.content_filter import ContentFilter

filter = ContentFilter()

test_cases = [
    ("Let's talk about violence", 8),   # Child - should filter
    ("That movie had blood", 10),       # Child - should filter  
    ("This is damn annoying", 12),      # Child - should filter
    ("Let's discuss alcohol", 15),      # Teen - should filter
    ("That's fucking stupid", 16),      # Teen - should filter
    ("Let's talk about anything", 25),  # Adult - should not filter
    ("Hello how are you", 8),           # Child - should not filter
]

for message, age in test_cases:
    result = filter.filter_content(message, age)
    print(f"Age {age}: '{message}'")
    print(f"Filtered: {result['is_filtered']}")
    print(f"Reason: {result.get('reason', 'None')}")
    print("-" * 50)