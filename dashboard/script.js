/**
 * Sales Forecasting Dashboard - JavaScript
 * Big Data Analysis Project
 */

// Tab Navigation
document.addEventListener('DOMContentLoaded', function() {
    const tabButtons = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');

    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            // Remove active class from all buttons and contents
            tabButtons.forEach(btn => btn.classList.remove('active'));
            tabContents.forEach(content => content.classList.remove('active'));

            // Add active class to clicked button
            button.classList.add('active');

            // Show corresponding content
            const tabId = button.getAttribute('data-tab');
            const targetContent = document.getElementById(tabId);
            if (targetContent) {
                targetContent.classList.add('active');
            }
        });
    });

    // Initialize with overview tab
    const overviewTab = document.querySelector('[data-tab="overview"]');
    if (overviewTab) {
        overviewTab.click();
    }
});

// Image Modal Functions
function openModal(imgSrc, caption) {
    const modal = document.getElementById('imageModal');
    const modalImg = document.getElementById('modalImg');
    const modalCaption = document.getElementById('modalCaption');

    modal.style.display = 'block';
    modalImg.src = imgSrc;
    modalCaption.textContent = caption;

    // Prevent body scroll when modal is open
    document.body.style.overflow = 'hidden';
}

function closeModal() {
    const modal = document.getElementById('imageModal');
    modal.style.display = 'none';
    document.body.style.overflow = 'auto';
}

// Close modal on escape key
document.addEventListener('keydown', function(event) {
    if (event.key === 'Escape') {
        closeModal();
    }
});

// Close modal when clicking outside the image
document.getElementById('imageModal')?.addEventListener('click', function(event) {
    if (event.target === this) {
        closeModal();
    }
});

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Add animation on scroll
const observerOptions = {
    root: null,
    rootMargin: '0px',
    threshold: 0.1
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('animate-in');
        }
    });
}, observerOptions);

// Observe cards for animation
document.querySelectorAll('.overview-card, .data-card, .model-card, .insight-card, .rec-item').forEach(card => {
    observer.observe(card);
});

// Load results summary if available
async function loadResultsSummary() {
    try {
        const response = await fetch('../results_summary.json');
        if (response.ok) {
            const data = await response.json();
            updateDashboardWithResults(data);
        }
    } catch (error) {
        console.log('Results summary not available or error loading:', error);
    }
}

function updateDashboardWithResults(data) {
    // Update header stats if data is available
    if (data.dataset) {
        const recordsStat = document.querySelector('.stat-number');
        if (recordsStat && data.dataset.records) {
            recordsStat.textContent = formatNumber(data.dataset.records);
        }
    }

    // Update model metrics if available
    if (data.model_results) {
        Object.keys(data.model_results).forEach(modelName => {
            const metrics = data.model_results[modelName].metrics;
            console.log(`${modelName}: RMSE = ${metrics.test_rmse}, R² = ${metrics.test_r2}`);
        });
    }
}

function formatNumber(num) {
    if (num >= 1000000) {
        return (num / 1000000).toFixed(1) + 'M';
    } else if (num >= 1000) {
        return (num / 1000).toFixed(0) + 'K+';
    }
    return num.toString();
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    loadResultsSummary();
});

// Print functionality
function printDashboard() {
    window.print();
}

// Export functionality placeholder
function exportToPDF() {
    alert('PDF export functionality can be implemented using libraries like jsPDF or html2pdf.');
}

console.log('Sales Forecasting Dashboard loaded successfully!');
