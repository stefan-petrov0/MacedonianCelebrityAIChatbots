const chatForm = document.getElementById('chatForm');
const userInput = document.getElementById('userInput');
const chatMessages = document.getElementById('chatMessages');
let firstMessage = false;

chatForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const message = userInput.value.trim();
    if (!message) return;

    const userMsgEl = document.createElement('div');
    userMsgEl.className = 'flex justify-end';
    userMsgEl.innerHTML = `
    <div class="bg-blue-600 text-white p-3 rounded-lg shadow max-w-xs">
        <p>${message}</p>
    </div>
    `;
    chatMessages.appendChild(userMsgEl);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    userInput.value = '';

    try {
    const res = await fetch(`/communicate/${botId}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message })
    });

    const data = await res.json();

    if (data.reply) {
        const botMsgEl = document.createElement('div');
        botMsgEl.className = 'flex justify-start';
        botMsgEl.innerHTML = `
        <div class="bg-white dark:bg-gray-700 p-3 rounded-lg shadow max-w-xs">
            <p>${data.reply}</p>
        </div>
        `;
        chatMessages.appendChild(botMsgEl);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    } else {
        alert('Грешка при добивање одговор.');
    }

    } catch (err) {
    console.error('API error:', err);
    alert('Грешка при комуникација со серверот.');
    }
});