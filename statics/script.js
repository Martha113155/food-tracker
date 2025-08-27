document.addEventListener('DOMContentLoaded', () => {
    // Animate menu items or order rows sequentially
    gsap.from('.menu-item, .order-row', {
        opacity: 0,
        y: 50,
        duration: 1,
        stagger: 0.2,
        ease: 'power2.out'
    });

    // Form submission animation (intercept for demo effect, then submit)
    const form = document.getElementById('order-form');
    if (form) {
        form.addEventListener('submit', (event) => {
            // Prevent immediate submit for animation
            event.preventDefault();
            const message = document.getElementById('success-message');
            message.textContent = 'Order placed successfully! Redirecting...';
            gsap.to(message, {
                opacity: 1,
                y: -20,
                duration: 0.5,
                onComplete: () => {
                    // Now submit the form after animation
                    form.submit();
                }
            });
        });
    }
});