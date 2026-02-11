document.addEventListener('DOMContentLoaded', async () => {
    // 1. Fetch Data
    try {
        const response = await fetch('stats.json'); // In production this would be the actual API Endpoint
        const data = await response.json();
        
        // 2. Animate Numbers
        animateValue("total-volume", 0, Math.round(data.total_near_volume), 2000);
        animateValue("total-jobs", 0, data.total_jobs, 1500);
        animateValue("active-jobs", 0, data.active_jobs, 1500);
        
        // 3. Render Chart
        renderChart(data.velocity_30d);
        
        // 4. Setup Copy Button
        const copyBtn = document.getElementById('copy-btn');
        if (copyBtn) {
            copyBtn.addEventListener('click', () => {
                const url = window.location.origin + window.location.pathname + 'stats.json';
                navigator.clipboard.writeText(url).then(() => {
                    const originalText = copyBtn.textContent;
                    copyBtn.textContent = 'Copied!';
                    copyBtn.classList.add('success');
                    setTimeout(() => {
                        copyBtn.textContent = originalText;
                        copyBtn.classList.remove('success');
                    }, 2000);
                });
            });
        }
        
    } catch (e) {
        console.error("Failed to load stats:", e);
    }
});

function animateValue(id, start, end, duration) {
    const obj = document.getElementById(id);
    let startTimestamp = null;
    const step = (timestamp) => {
        if (!startTimestamp) startTimestamp = timestamp;
        const progress = Math.min((timestamp - startTimestamp) / duration, 1);
        const current = Math.floor(progress * (end - start) + start);
        obj.innerHTML = current.toLocaleString();
        if (progress < 1) {
            window.requestAnimationFrame(step);
        }
    };
    window.requestAnimationFrame(step);
}

function renderChart(velocityData) {
    const ctx = document.getElementById('velocityChart').getContext('2d');
    
    const labels = velocityData.map(d => formatDate(d.date));
    const counts = velocityData.map(d => d.count);

    // Gradient
    const gradient = ctx.createLinearGradient(0, 0, 0, 400);
    gradient.addColorStop(0, 'rgba(0, 236, 151, 0.5)');
    gradient.addColorStop(1, 'rgba(0, 236, 151, 0.0)');

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'New Jobs',
                data: counts,
                fill: true,
                backgroundColor: gradient,
                borderColor: '#00ec97',
                borderWidth: 2,
                pointBackgroundColor: '#00ec97',
                pointRadius: 3,
                pointHoverRadius: 6,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: 'rgba(20, 20, 20, 0.9)',
                    titleColor: '#888',
                    bodyColor: '#fff',
                    bodyFont: { size: 14, weight: 'bold' },
                    padding: 12,
                    displayColors: false,
                    callbacks: {
                        label: function(context) {
                            return context.parsed.y + ' Jobs';
                        }
                    }
                }
            },
            scales: {
                x: {
                    grid: { display: false, drawBorder: false },
                    ticks: { color: '#555', maxTicksLimit: 7 }
                },
                y: {
                    grid: { color: 'rgba(255,255,255,0.05)', drawBorder: false },
                    ticks: { color: '#555', beginAtZero: true }
                }
            }
        }
    });
}

function formatDate(dateStr) {
    const date = new Date(dateStr);
    return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
}
