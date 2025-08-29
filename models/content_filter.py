class ContentFilter:
    def __init__(self):
        """Initialize the content filtering model."""
        self.filtered_content = {
            'child': [  # Ages 0-12
                "violence", "blood", "kill", "murder", "fight", "gun", "weapon",
                "sex", "sexual", "nude", "naked", "porn", 
                "fuck", "shit", "bitch", "damn", 
                "drug", "drugs", "alcohol", "beer", "wine", "cigarette",
                "frustrated", "angry", "mad", "hate", "stupid", "annoying",
                "terrible", "awful", "horrible"
            ],
            'teen': [  # Ages 13-17  
                "hardcore violence", "gore", "extreme violence",
                "hardcore porn", "explicit sexual",
                "fuck", "shit", "bitch", "cunt",
                "cocaine", "heroin", "meth", "hard drugs"
            ],
            'adult': []  # No filtering for adults
        }
        
    def filter_content(self, text, user_age):
        """Filter content based on user age."""
        # Determine age group
        if user_age <= 12:
            age_group = 'child'
        elif user_age <= 17:
            age_group = 'teen'
        else:
            age_group = 'adult'
        
        # If adult, no filtering
        if age_group == 'adult':
            return {
                'is_filtered': False,
                'reason': None,
                'age_group': age_group
            }
        
        text_lower = text.lower()
        
        # Check for filtered content
        for keyword in self.filtered_content[age_group]:
            if keyword in text_lower:
                return {
                    'is_filtered': True,
                    'reason': f'Inappropriate content for age {user_age}: {keyword}',
                    'age_group': age_group,
                    'matched_keyword': keyword
                }
        
        return {
            'is_filtered': False,
            'reason': None,
            'age_group': age_group
        }