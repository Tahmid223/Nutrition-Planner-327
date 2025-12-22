// Calculator utilities and helper functions

document.addEventListener('DOMContentLoaded', function() {
    
    // BMI Calculator (if needed for future features)
    function calculateBMI(weight, height) {
        // weight in kg, height in cm
        const heightInMeters = height / 100;
        return (weight / (heightInMeters * heightInMeters)).toFixed(2);
    }
    
    // BMR Calculator (client-side validation)
    function calculateBMR(weight, height, age, gender) {
        if (gender === 'M') {
            return (10 * weight) + (6.25 * height) - (5 * age) + 5;
        } else {
            return (10 * weight) + (6.25 * height) - (5 * age) - 161;
        }
    }
    
    // TDEE Calculator
    function calculateTDEE(bmr, activityLevel) {
        const multipliers = {
            'sedentary': 1.2,
            'lightly_active': 1.375,
            'moderately_active': 1.55,
            'very_active': 1.725,
            'extremely_active': 1.9
        };
        return bmr * (multipliers[activityLevel] || 1.2);
    }
    
    // Weight difference calculator
    function getWeightDifference(current, target) {
        const diff = Math.abs(current - target);
        const direction = current > target ? 'lose' : 'gain';
        return { difference: diff.toFixed(2), direction: direction };
    }
    
    // Calorie deficit/surplus calculator
    function getCalorieAdjustment(goal) {
        const adjustments = {
            'lose': -500,
            'gain': 500,
            'maintain': 0
        };
        return adjustments[goal] || 0;
    }
    
    // Export functions for use in other scripts
    window.NutriTrackCalc = {
        calculateBMI: calculateBMI,
        calculateBMR: calculateBMR,
        calculateTDEE: calculateTDEE,
        getWeightDifference: getWeightDifference,
        getCalorieAdjustment: getCalorieAdjustment
    };
    
    console.log('Calculator utilities loaded');
});

// Real-time preview for measurements (optional)
function setupMeasurementPreview() {
    const heightInput = document.querySelector('input[name="height"]');
    const currentWeightInput = document.querySelector('input[name="current_weight"]');
    const targetWeightInput = document.querySelector('input[name="target_weight"]');
    
    if (heightInput && currentWeightInput && targetWeightInput) {
        const previewDiv = document.createElement('div');
        previewDiv.className = 'alert alert-info mt-3';
        previewDiv.id = 'measurement-preview';
        
        const form = heightInput.closest('form');
        if (form) {
            form.appendChild(previewDiv);
        }
        
        function updatePreview() {
            const height = parseFloat(heightInput.value);
            const current = parseFloat(currentWeightInput.value);
            const target = parseFloat(targetWeightInput.value);
            
            if (height && current && target) {
                const diff = Math.abs(current - target).toFixed(1);
                const direction = current > target ? 'lose' : 'gain';
                const bmi = window.NutriTrackCalc.calculateBMI(current, height);
                
                previewDiv.innerHTML = `
                    <strong>Preview:</strong><br>
                    Current BMI: ${bmi}<br>
                    You need to ${direction} ${diff} kg to reach your target.
                `;
                previewDiv.style.display = 'block';
            } else {
                previewDiv.style.display = 'none';
            }
        }
        
        heightInput.addEventListener('input', updatePreview);
        currentWeightInput.addEventListener('input', updatePreview);
        targetWeightInput.addEventListener('input', updatePreview);
    }
}

// Initialize on DOM ready
document.addEventListener('DOMContentLoaded', setupMeasurementPreview);
