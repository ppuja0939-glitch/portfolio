document.addEventListener('DOMContentLoaded', () => {
    const chatToggleBtn = document.getElementById('chat-toggle-btn');
    const chatContainer = document.getElementById('chat-container');
    const chatCloseBtn = document.getElementById('chat-close-btn');
    const chatInput = document.getElementById('chat-input');
    const chatSendBtn = document.getElementById('chat-send-btn');
    const chatMessages = document.getElementById('chat-messages');

    // Toggle Chat Window
    chatToggleBtn.addEventListener('click', () => {
        chatContainer.classList.toggle('hidden');
        if (!chatContainer.classList.contains('hidden')) {
            chatInput.focus();
        }
    });

    chatCloseBtn.addEventListener('click', () => {
        chatContainer.classList.add('hidden');
    });

    // Send Message Logic
    async function sendMessage() {
        const message = chatInput.value.trim();
        if (!message) return;

        // Add User Message to UI
        appendMessage(message, 'user-message');
        chatInput.value = '';
        chatInput.disabled = true;

        // Add Loading Indicator
        const loadingId = appendMessage('Typing...', 'bot-message', true);

        try {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ message: message })
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const data = await response.json();

            // Remove Loading Indicator
            removeMessage(loadingId);

            // Add Bot Response to UI
            appendMessage(data.response, 'bot-message');

        } catch (error) {
            console.error('Error:', error);
            removeMessage(loadingId);
            appendMessage('Sorry, something went wrong. Please try again.', 'bot-message');
        } finally {
            chatInput.disabled = false;
            chatInput.focus();
        }
    }

    chatSendBtn.addEventListener('click', sendMessage);

    chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });

    function appendMessage(text, className, isLoading = false) {
        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message', className);
        messageDiv.innerText = text;
        const id = 'msg-' + Date.now();
        messageDiv.id = id;
        chatMessages.appendChild(messageDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
        return id;
    }

    function removeMessage(id) {
        const element = document.getElementById(id);
        if (element) {
            element.remove();
        }
    }

    // Make function available globally for onclick events
    window.sendQuickMessage = function (text) {
        chatInput.value = text;
        sendMessage();
    };
});
