document.addEventListener('DOMContentLoaded', () => {
    const acceptBtn = document.getElementById('accept-btn');
    const introOverlay = document.getElementById('intro-overlay');
    const mainContent = document.querySelector('.main-content');
    const su34Asset = document.getElementById('su34-asset');
    const yippieText = document.getElementById('yippie-text');
    const gmailBtn = document.querySelector('.gmail-btn');
    const gmailText = document.getElementById('gmail-text');

    // Handle Intro Acceptance
    acceptBtn.addEventListener('click', () => {
        introOverlay.style.opacity = '0';
        setTimeout(() => {
            introOverlay.classList.add('hidden');
            mainContent.classList.remove('hidden');
        }, 500);
    });

    // Yippie Sound
    const yippieAudio = new Audio('/static/yippee.mp3');

    // Su-34 Jump & Flip Interaction
    su34Asset.addEventListener('click', () => {
        yippieAudio.currentTime = 0;
        yippieAudio.play().catch(e => console.log("Audio play failed:", e));

        // Add jump class (with flip in CSS)
        su34Asset.classList.remove('jump');
        void su34Asset.offsetWidth; // Trigger reflow
        su34Asset.classList.add('jump');

        // Show Yippie text
        yippieText.style.display = 'block';
        setTimeout(() => {
            yippieText.style.display = 'none';
        }, 800);
    });

    // Gmail Reveal
    if (gmailBtn) {
        gmailBtn.addEventListener('click', () => {
            const email = gmailBtn.getAttribute('data-email');
            gmailText.textContent = email;
            gmailText.style.color = '#fff';
            gmailText.style.opacity = '1';
        });
    }
});
