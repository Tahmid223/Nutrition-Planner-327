// Wizard Navigation and State Management

document.addEventListener('DOMContentLoaded', function() {
    
    // Auto-submit on selection for single-choice steps
    const radioInputs = document.querySelectorAll('input[type="radio"]');
    
    radioInputs.forEach(radio => {
        radio.addEventListener('change', function() {
            // Add visual feedback
            const card = this.closest('label');
            if (card) {
                // Remove selection from siblings
                const siblings = card.parentElement.querySelectorAll('label');
                siblings.forEach(sibling => {
                    sibling.classList.remove('selected');
                });
                
                // Add selection to current
                card.classList.add('selected');
            }
        });
    });
    
    // Form navigation with validation
    const wizardForms = document.querySelectorAll('form');
    
    wizardForms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const submitBtn = form.querySelector('button[type="submit"]');
            
            // Show loading state
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Loading...';
            }
        });
    });
    
    // Progress animation
    animateProgress();
});

function animateProgress() {
    const progressBar = document.querySelector('.progress-bar');
    if (progressBar) {
        const targetWidth = progressBar.style.width;
        progressBar.style.width = '0%';
        
        setTimeout(() => {
            progressBar.style.width = targetWidth;
        }, 100);
    }
}

// Save wizard state to localStorage (optional)
function saveWizardState(step, data) {
    const wizardState = JSON.parse(localStorage.getItem('wizardState') || '{}');
    wizardState[step] = data;
    localStorage.setItem('wizardState', JSON.stringify(wizardState));
}

function clearWizardState() {
    localStorage.removeItem('wizardState');
}
