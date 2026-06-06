document.addEventListener('DOMContentLoaded', () => {
    // 1. Highlight the active navigation link based on current URL
    const navLinks = document.querySelectorAll('nav ul li a');
    const currentPath = window.location.pathname.split('/').pop() || 'index.html';
    
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    // 2. Smooth reveal animation for elements on scroll
    const animateElements = document.querySelectorAll('.animate');
    
    const revealOnScroll = () => {
        const windowHeight = window.innerHeight;
        const revealPoint = 100;
        
        animateElements.forEach(el => {
            const elTop = el.getBoundingClientRect().top;
            if (elTop < windowHeight - revealPoint) {
                // If animation hasn't started yet, give it opacity 1 manually via inline style or let class handle it
                // We use animation-fill-mode: forwards in CSS, so adding a class to trigger might be better if we weren't using straight @keyframes on load
                // But since they have .animate by default, they trigger on load. Let's re-trigger them if needed or adjust for scroll.
                el.style.animationPlayState = 'running';
            } else {
                // Pause if out of view (optional)
                el.style.animationPlayState = 'paused';
            }
        });
    };

    // Make sure animations only play when in view
    animateElements.forEach(el => {
        el.style.animationPlayState = 'paused';
    });
    
    window.addEventListener('scroll', revealOnScroll);
    revealOnScroll(); // Trigger once on load

    // 3. Dynamic Progress Bars (For Skills Page)
    const progressBars = document.querySelectorAll('.progress-fill');
    if (progressBars.length > 0) {
        setTimeout(() => {
            progressBars.forEach(bar => {
                const width = bar.getAttribute('data-width');
                bar.style.width = width + '%';
            });
        }, 500); // slight delay for effect
    }
});
