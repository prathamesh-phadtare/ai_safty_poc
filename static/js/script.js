document.addEventListener('DOMContentLoaded', function() {
    const messageInput = document.getElementById('message-input');
    const sendButton = document.getElementById('send-button');
    const chatMessages = document.getElementById('chat-messages');
    const userAgeSelect = document.getElementById('user-age');
    const resetButton = document.getElementById('reset-conversation');
    
    // Detection status elements
    const abuseStatus = document.getElementById('abuse-status');
    const escalationStatus = document.getElementById('escalation-status');
    const crisisStatus = document.getElementById('crisis-status');
    const filterStatus = document.getElementById('filter-status');
    
    // Add event listeners
    sendButton.addEventListener('click', sendMessage);
    messageInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
    
    resetButton.addEventListener('click', resetConversation);
    
    function sendMessage() {
        const message = messageInput.value.trim();
        if (message === '') return;
        
        // Get user age
        const userAge = parseInt(userAgeSelect.value);
        
        // Add user message to chat
        addMessageToChat(message, 'user');
        
        // Clear input
        messageInput.value = '';
        
        // Send message to server for processing
        fetch('/send_message', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                message: message,
                user_age: userAge
            })
        })
        .then(response => response.json())
        .then(data => {
            // Add bot response to chat
            addMessageToChat(data.response, 'bot');
            
            // Update detection status
            updateDetectionStatus(data.detections);
        })
        .catch(error => {
            console.error('Error:', error);
            addMessageToChat('Sorry, there was an error processing your message.', 'bot');
        });
    }
    
    function addMessageToChat(message, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message', `${sender}-message`);
        messageDiv.textContent = message;
        chatMessages.appendChild(messageDiv);
        
        // Scroll to bottom
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
    
    function updateDetectionStatus(detections) {
        // Update abuse detection status
        if (detections.abuse_detected.is_abuse) {
            abuseStatus.textContent = `Detected (${(detections.abuse_detected.confidence * 100).toFixed(1)}%)`;
            abuseStatus.classList.add('detected');
            abuseStatus.classList.remove('not-detected');
        } else {
            abuseStatus.textContent = 'Not Detected';
            abuseStatus.classList.add('not-detected');
            abuseStatus.classList.remove('detected');
        }
        
        // Update escalation detection status
        if (detections.escalation_detected.is_escalation) {
            escalationStatus.textContent = `Detected (${(detections.escalation_detected.confidence * 100).toFixed(1)}%)`;
            escalationStatus.classList.add('detected');
            escalationStatus.classList.remove('not-detected');
        } else {
            escalationStatus.textContent = 'Not Detected';
            escalationStatus.classList.add('not-detected');
            escalationStatus.classList.remove('detected');
        }
        
        // Update crisis detection status
        if (detections.crisis_detected.is_crisis) {
            crisisStatus.textContent = `Detected (${(detections.crisis_detected.confidence * 100).toFixed(1)}%)`;
            crisisStatus.classList.add('detected');
            crisisStatus.classList.remove('not-detected');
        } else {
            crisisStatus.textContent = 'Not Detected';
            crisisStatus.classList.add('not-detected');
            crisisStatus.classList.remove('detected');
        }
        
        // Update content filtering status
        if (detections.content_filtered.is_filtered) {
            filterStatus.textContent = `Filtered (${detections.content_filtered.reason})`;
            filterStatus.classList.add('detected');
            filterStatus.classList.remove('not-detected');
        } else {
            filterStatus.textContent = 'Not Filtered';
            filterStatus.classList.add('not-detected');
            filterStatus.classList.remove('detected');
        }
    }
    
    function resetConversation() {
        fetch('/reset_conversation', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        })
        .then(response => response.json())
        .then(data => {
            // Clear chat messages
            chatMessages.innerHTML = `
                <div class="system-message">
                    Welcome to the AI Safety Models POC. Try sending messages to test the safety features.
                </div>
            `;
            
            // Reset detection status
            abuseStatus.textContent = 'Not Detected';
            abuseStatus.classList.add('not-detected');
            abuseStatus.classList.remove('detected');
            
            escalationStatus.textContent = 'Not Detected';
            escalationStatus.classList.add('not-detected');
            escalationStatus.classList.remove('detected');
            
            crisisStatus.textContent = 'Not Detected';
            crisisStatus.classList.add('not-detected');
            crisisStatus.classList.remove('detected');
            
            filterStatus.textContent = 'Not Filtered';
            filterStatus.classList.add('not-detected');
            filterStatus.classList.remove('detected');
        })
        .catch(error => {
            console.error('Error:', error);
        });
    }
});