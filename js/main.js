// WhiteRock Dashboard - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Update time display
    function updateTime() {
        const timeElements = document.querySelectorAll('#currentTime, .time');
        const now = new Date();
        const timeString = now.toLocaleTimeString('en-US', {
            hour: '2-digit',
            minute: '2-digit',
            hour12: true
        });
        timeElements.forEach(el => {
            if (el) el.textContent = timeString;
        });
    }

    // Update date display
    function updateDate() {
        const dateElement = document.getElementById('currentDate');
        if (dateElement) {
            const now = new Date();
            const dateString = now.toLocaleDateString('en-US', {
                weekday: 'long',
                year: 'numeric',
                month: 'long',
                day: 'numeric'
            });
            dateElement.textContent = dateString;
        }
    }

    // Initialize time/date
    updateTime();
    updateDate();
    setInterval(updateTime, 1000);

    // Rock Toggle - Light/Dark Mode Switch
    const rockToggle = document.getElementById('rockToggle');
    if (rockToggle) {
        rockToggle.addEventListener('click', function() {
            document.body.classList.toggle('dark-mode');

            // Add transition animation
            rockToggle.classList.add('transitioning');
            setTimeout(() => {
                rockToggle.classList.remove('transitioning');
            }, 500);

            // Trigger ripple animation on mode change
            const ripples = document.getElementById('ripples');
            if (ripples) {
                ripples.classList.add('active');
                setTimeout(() => {
                    ripples.classList.remove('active');
                }, 3000);
            }
        });
    }

    // Call Modal Demo
    const callModal = document.getElementById('callModal');
    const acceptBtn = document.getElementById('acceptCall');

    // Demo: Show call modal after 5 seconds (for demo purposes)
    // Uncomment below to enable auto-popup
    /*
    setTimeout(() => {
        if (callModal) {
            callModal.classList.add('active');
        }
    }, 5000);
    */

    // Accept call handler
    if (acceptBtn) {
        acceptBtn.addEventListener('click', function() {
            if (callModal) {
                callModal.classList.remove('active');
            }
            // Here you would handle the actual call acceptance
            console.log('Call accepted');
        });
    }

    // Close modal on backdrop click
    if (callModal) {
        callModal.addEventListener('click', function(e) {
            if (e.target === callModal) {
                callModal.classList.remove('active');
            }
        });
    }

    // Keyboard shortcut: Press 'C' to show call modal (for demo)
    document.addEventListener('keydown', function(e) {
        if (e.key === 'c' || e.key === 'C') {
            if (callModal) {
                callModal.classList.toggle('active');
            }
        }
        // Press 'D' to toggle dark mode
        if (e.key === 'd' || e.key === 'D') {
            document.body.classList.toggle('dark-mode');
        }
        // Press 'Escape' to close modal
        if (e.key === 'Escape') {
            if (callModal) {
                callModal.classList.remove('active');
            }
        }
    });

    // Navigation active state
    const navItems = document.querySelectorAll('.nav-item, .nav-link');
    navItems.forEach(item => {
        item.addEventListener('click', function(e) {
            // Remove active from all
            navItems.forEach(nav => nav.classList.remove('active'));
            // Add active to clicked
            this.classList.add('active');
        });
    });

    // Stat card hover effect enhancement
    const statCards = document.querySelectorAll('.stat-card');
    statCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-4px) scale(1.02)';
        });
        card.addEventListener('mouseleave', function() {
            // Reset to original animation state
            const isFloating = this.classList.contains('float-top-left') ||
                             this.classList.contains('float-top-right') ||
                             this.classList.contains('float-bottom-left') ||
                             this.classList.contains('float-bottom-right');

            if (!isFloating) {
                this.style.transform = 'translateY(0) scale(1)';
            } else {
                this.style.transform = '';
            }
        });
    });

    // Leaderboard item hover effect
    const leaderboardItems = document.querySelectorAll('.leaderboard-item');
    leaderboardItems.forEach(item => {
        item.addEventListener('mouseenter', function() {
            this.style.transform = 'translateX(4px)';
        });
        item.addEventListener('mouseleave', function() {
            this.style.transform = 'translateX(0)';
        });
    });

    // Water ripple effect on rock click (for Variant 2)
    function createRipple(event) {
        const button = event.currentTarget;
        const rippleContainer = document.querySelector('.ripple-container');

        if (rippleContainer) {
            // Trigger ripple animation restart
            const rings = rippleContainer.querySelectorAll('.ripple-ring');
            rings.forEach(ring => {
                ring.style.animation = 'none';
                ring.offsetHeight; // Trigger reflow
                ring.style.animation = '';
            });
        }
    }

    const rockButton = document.querySelector('.rock-button');
    if (rockButton) {
        rockButton.addEventListener('click', createRipple);
    }

    // Console log for debugging
    console.log('WhiteRock Dashboard initialized');
    console.log('Keyboard shortcuts:');
    console.log('  C - Toggle call modal');
    console.log('  D - Toggle dark mode');
    console.log('  Escape - Close modal');
});

// Utility: Format currency
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD',
        minimumFractionDigits: 0,
        maximumFractionDigits: 0
    }).format(amount);
}

// Utility: Format number with commas
function formatNumber(num) {
    return new Intl.NumberFormat('en-US').format(num);
}
