document.getElementById('search').addEventListener('input', function () {
    const term = this.value.toLowerCase();
    document.querySelectorAll('.bot-card').forEach(card => {
        const name = card.dataset.name.toLowerCase();
        card.style.display = name.includes(term) ? '' : 'none';
    });
});

document.getElementById('searchMobile').addEventListener('input', function () {
    const term = this.value.toLowerCase();
    document.querySelectorAll('.bot-card').forEach(card => {
        const name = card.dataset.name.toLowerCase();
        card.style.display = name.includes(term) ? '' : 'none';
    });
});