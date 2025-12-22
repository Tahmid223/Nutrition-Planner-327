// Chart.js Configuration for Weight Tracking

function renderWeightChart(data) {
    const ctx = document.getElementById('weightChart');
    
    if (!ctx) {
        console.error('Chart canvas not found');
        return;
    }
    
    const chartContext = ctx.getContext('2d');
    
    // Prepare target weight line
    let targetData = [];
    if (data.target) {
        targetData = Array(data.dates.length).fill(data.target);
    }
    
    // Create datasets
    const datasets = [{
        label: 'Weight (kg)',
        data: data.weights,
        borderColor: '#10b981',
        backgroundColor: 'rgba(16, 185, 129, 0.1)',
        tension: 0.4,
        fill: true,
        pointRadius: 5,
        pointHoverRadius: 7,
        pointBackgroundColor: '#10b981',
        pointBorderColor: '#fff',
        pointBorderWidth: 2
    }];
    
    // Add target weight line if available
    if (data.target) {
        datasets.push({
            label: 'Target Weight',
            data: targetData,
            borderColor: '#ef4444',
            borderDash: [10, 5],
            borderWidth: 2,
            pointRadius: 0,
            fill: false
        });
    }
    
    // Create chart
    new Chart(chartContext, {
        type: 'line',
        data: {
            labels: data.dates,
            datasets: datasets
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: true,
                    position: 'top',
                    labels: {
                        usePointStyle: true,
                        padding: 15,
                        font: {
                            size: 12,
                            weight: 'bold'
                        }
                    }
                },
                tooltip: {
                    mode: 'index',
                    intersect: false,
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    padding: 12,
                    titleFont: {
                        size: 14,
                        weight: 'bold'
                    },
                    bodyFont: {
                        size: 13
                    },
                    callbacks: {
                        label: function(context) {
                            let label = context.dataset.label || '';
                            if (label) {
                                label += ': ';
                            }
                            if (context.parsed.y !== null) {
                                label += context.parsed.y + ' kg';
                            }
                            return label;
                        }
                    }
                }
            },
            scales: {
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        font: {
                            size: 11
                        }
                    }
                },
                y: {
                    beginAtZero: false,
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
                    },
                    ticks: {
                        callback: function(value) {
                            return value + ' kg';
                        },
                        font: {
                            size: 11
                        }
                    }
                }
            },
            interaction: {
                mode: 'nearest',
                axis: 'x',
                intersect: false
            }
        }
    });
}

// Initialize chart when DOM is ready
document.addEventListener('DOMContentLoaded', function() {
    console.log('Charts.js loaded successfully');
});
