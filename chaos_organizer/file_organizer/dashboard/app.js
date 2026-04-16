// Global chart instances
let categoriesChart = null;
let activityChart = null;
let fileTypesChart = null;

console.log('Dashboard JavaScript loaded!');

const API = "http://127.0.0.1:8001/analytics";

// Chart color schemes
const chartColors = {
    primary: [
        '#2563eb', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6',
        '#06b6d4', '#84cc16', '#f97316', '#ec4899', '#6b7280'
    ],
    secondary: [
        'rgba(37, 99, 235, 0.8)', 'rgba(16, 185, 129, 0.8)', 'rgba(245, 158, 11, 0.8)',
        'rgba(239, 68, 68, 0.8)', 'rgba(139, 92, 246, 0.8)', 'rgba(6, 182, 212, 0.8)',
        'rgba(132, 204, 22, 0.8)', 'rgba(249, 115, 22, 0.8)', 'rgba(236, 72, 153, 0.8)',
        'rgba(107, 114, 128, 0.8)'
    ]
};

// Utility functions
function formatBytes(bytes) {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + ' ' + sizes[i];
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
}

// -----------------------------
// LOAD ALL DATA
// -----------------------------
async function loadDashboard() {
    console.log('Loading dashboard data...');
    console.log('API base URL:', API);

    try {
        // Load all data in parallel
        const [categories, activity, duplicates, fileTypes, recent, storage] = await Promise.all([
            fetch(`${API}/categories`).then(res => {
                console.log('Categories response:', res.status, res.statusText);
                if (!res.ok) throw new Error(`Categories: ${res.status}`);
                return res.json();
            }),
            fetch(`${API}/activity`).then(res => {
                console.log('Activity response:', res.status, res.statusText);
                if (!res.ok) throw new Error(`Activity: ${res.status}`);
                return res.json();
            }),
            fetch(`${API}/duplicates`).then(res => {
                console.log('Duplicates response:', res.status, res.statusText);
                if (!res.ok) throw new Error(`Duplicates: ${res.status}`);
                return res.json();
            }),
            fetch(`${API}/file-types`).then(res => {
                console.log('File-types response:', res.status, res.statusText);
                if (!res.ok) throw new Error(`File-types: ${res.status}`);
                return res.json();
            }),
            fetch(`${API}/recent`).then(res => {
                console.log('Recent response:', res.status, res.statusText);
                if (!res.ok) throw new Error(`Recent: ${res.status}`);
                return res.json();
            }),
            fetch(`${API}/storage`).then(res => {
                console.log('Storage response:', res.status, res.statusText);
                if (!res.ok) throw new Error(`Storage: ${res.status}`);
                return res.json();
            })
        ]);

        console.log('Data loaded successfully:', { categories, activity, duplicates, fileTypes, recent, storage });

        // Update overview metrics
        updateOverviewMetrics(categories, duplicates, storage);

        // Update detailed sections
        updateCategories(categories);
        updateActivity(activity);
        updateFileTypes(fileTypes);
        updateRecentActivity(recent);
        updateStorage(storage);

        console.log('Dashboard updated successfully');

    } catch (error) {
        console.error('Error loading dashboard data:', error);
        showError(`Failed to load dashboard data: ${error.message}`);
    }
}

// -----------------------------
// OVERVIEW METRICS
// -----------------------------
function updateOverviewMetrics(categories, duplicates, storage) {
    // Total files
    const totalFiles = categories.reduce((sum, cat) => sum + cat.count, 0);
    document.getElementById('total-files').textContent = totalFiles.toLocaleString();

    // Duplicates
    document.getElementById('duplicate-count').textContent = duplicates.duplicate_files || 0;

    // Categories
    document.getElementById('category-count').textContent = categories.length;

    // Storage
    const totalStorage = storage.reduce((sum, cat) => sum + cat.size_bytes, 0);
    document.getElementById('storage-size').textContent = formatBytes(totalStorage);
}

// -----------------------------
// CATEGORY DISTRIBUTION CHART
// -----------------------------
function updateCategories(data) {
    try {
        console.log('Creating categories chart with data:', data);
        const ctx = document.getElementById('categoriesChart');
        if (!ctx) {
            console.error('Categories chart canvas not found');
            return;
        }

        // Destroy existing chart if it exists
        if (categoriesChart) {
            categoriesChart.destroy();
        }

        if (data.length === 0) {
            ctx.getContext('2d').clearRect(0, 0, ctx.width, ctx.height);
            ctx.getContext('2d').font = '16px Inter';
            ctx.getContext('2d').fillStyle = '#64748b';
            ctx.getContext('2d').textAlign = 'center';
            ctx.getContext('2d').fillText('No categories found', ctx.width / 2, ctx.height / 2);
            return;
        }

        const labels = data.map(cat => cat.category);
        const values = data.map(cat => cat.count);

        categoriesChart = new Chart(ctx, {
            type: 'pie',
            data: {
                labels: labels,
                datasets: [{
                    data: values,
                    backgroundColor: chartColors.primary.slice(0, data.length),
                    borderColor: chartColors.primary.slice(0, data.length).map(color => color.replace(')', ', 1)').replace('rgb', 'rgba')),
                    borderWidth: 2,
                    hoverBorderWidth: 3,
                    hoverBorderColor: '#ffffff'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            padding: 20,
                            usePointStyle: true,
                            font: {
                                size: 12,
                                family: 'Inter'
                            }
                        }
                    },
                    tooltip: {
                        backgroundColor: 'rgba(0, 0, 0, 0.8)',
                        titleColor: '#ffffff',
                        bodyColor: '#ffffff',
                        cornerRadius: 8,
                        displayColors: true,
                        callbacks: {
                            label: function(context) {
                                const total = context.dataset.data.reduce((a, b) => a + b, 0);
                                const percentage = ((context.parsed / total) * 100).toFixed(1);
                                return `${context.label}: ${context.parsed} files (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        });

        console.log('Categories chart created successfully');
    } catch (error) {
        console.error('Error creating categories chart:', error);
    }
}

// -----------------------------
// ACTIVITY OVER TIME CHART
// -----------------------------
function updateActivity(data) {
    const ctx = document.getElementById('activityChart').getContext('2d');

    // Destroy existing chart if it exists
    if (activityChart) {
        activityChart.destroy();
    }

    if (data.length === 0) {
        ctx.font = '16px Inter';
        ctx.fillStyle = '#64748b';
        ctx.textAlign = 'center';
        ctx.fillText('No activity data available', ctx.canvas.width / 2, ctx.canvas.height / 2);
        return;
    }

    const labels = data.map(activity => activity.date);
    const values = data.map(activity => activity.count);

    activityChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Files Organized',
                data: values,
                borderColor: '#2563eb',
                backgroundColor: 'rgba(37, 99, 235, 0.1)',
                borderWidth: 3,
                fill: true,
                tension: 0.4,
                pointBackgroundColor: '#ffffff',
                pointBorderColor: '#2563eb',
                pointBorderWidth: 2,
                pointRadius: 6,
                pointHoverRadius: 8,
                pointHoverBackgroundColor: '#2563eb',
                pointHoverBorderColor: '#ffffff',
                pointHoverBorderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
                    },
                    ticks: {
                        font: {
                            size: 12,
                            family: 'Inter'
                        }
                    }
                },
                x: {
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
                    },
                    ticks: {
                        font: {
                            size: 12,
                            family: 'Inter'
                        }
                    }
                }
            },
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    titleColor: '#ffffff',
                    bodyColor: '#ffffff',
                    cornerRadius: 8,
                    callbacks: {
                        title: function(context) {
                            return `Date: ${context[0].label}`;
                        },
                        label: function(context) {
                            return `Files organized: ${context.parsed.y}`;
                        }
                    }
                }
            }
        }
    });
}

// -----------------------------
// FILE TYPES CHART
// -----------------------------
function updateFileTypes(data) {
    const ctx = document.getElementById('fileTypesChart').getContext('2d');

    // Destroy existing chart if it exists
    if (fileTypesChart) {
        fileTypesChart.destroy();
    }

    if (data.length === 0) {
        ctx.font = '14px Inter';
        ctx.fillStyle = '#64748b';
        ctx.textAlign = 'center';
        ctx.fillText('No file types found', ctx.canvas.width / 2, ctx.canvas.height / 2);
        return;
    }

    const labels = data.map(type => type.extension.toUpperCase());
    const values = data.map(type => type.count);

    fileTypesChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                data: values,
                backgroundColor: chartColors.secondary.slice(0, data.length),
                borderColor: chartColors.primary.slice(0, data.length),
                borderWidth: 2,
                hoverBorderWidth: 3,
                hoverBorderColor: '#ffffff'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '60%',
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 15,
                        usePointStyle: true,
                        font: {
                            size: 11,
                            family: 'Inter'
                        }
                    }
                },
                tooltip: {
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    titleColor: '#ffffff',
                    bodyColor: '#ffffff',
                    cornerRadius: 8,
                    displayColors: true,
                    callbacks: {
                        label: function(context) {
                            const total = context.dataset.data.reduce((a, b) => a + b, 0);
                            const percentage = ((context.parsed / total) * 100).toFixed(1);
                            return `${context.label}: ${context.parsed} files (${percentage}%)`;
                        }
                    }
                }
            }
        }
    });
}

// -----------------------------
// RECENT ACTIVITY
// -----------------------------
function updateRecentActivity(data) {
    const container = document.getElementById("recent");

    if (data.length === 0) {
        container.innerHTML = '<li class="text-center">No recent activity</li>';
        return;
    }

    const html = data.slice(0, 10).map(activity => `
        <li>
            <strong>${activity.file}</strong> → ${activity.category}
            <br><small class="text-secondary">${formatDate(activity.timestamp)}</small>
        </li>
    `).join('');

    container.innerHTML = html;
}

// -----------------------------
// STORAGE USAGE (removed from UI but keeping function)
// -----------------------------
function updateStorage(data) {
    // Storage data is now shown in the overview metric card
    // This function is kept for potential future use
}

// -----------------------------
// ERROR HANDLING
// -----------------------------
function showError(message) {
    const errorHtml = `<div class="text-error text-center" style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);">${message}</div>`;

    // Show error in chart containers
    const categoriesCanvas = document.getElementById('categoriesChart');
    const activityCanvas = document.getElementById('activityChart');
    const fileTypesCanvas = document.getElementById('fileTypesChart');

    if (categoriesCanvas) {
        const ctx = categoriesCanvas.getContext('2d');
        ctx.clearRect(0, 0, categoriesCanvas.width, categoriesCanvas.height);
        ctx.font = '16px Inter';
        ctx.fillStyle = '#ef4444';
        ctx.textAlign = 'center';
        ctx.fillText(message, categoriesCanvas.width / 2, categoriesCanvas.height / 2);
    }

    if (activityCanvas) {
        const ctx = activityCanvas.getContext('2d');
        ctx.clearRect(0, 0, activityCanvas.width, activityCanvas.height);
        ctx.font = '16px Inter';
        ctx.fillStyle = '#ef4444';
        ctx.textAlign = 'center';
        ctx.fillText(message, activityCanvas.width / 2, activityCanvas.height / 2);
    }

    if (fileTypesCanvas) {
        const ctx = fileTypesCanvas.getContext('2d');
        ctx.clearRect(0, 0, fileTypesCanvas.width, fileTypesCanvas.height);
        ctx.font = '14px Inter';
        ctx.fillStyle = '#ef4444';
        ctx.textAlign = 'center';
        ctx.fillText(message, fileTypesCanvas.width / 2, fileTypesCanvas.height / 2);
    }

    // Show error in recent activity
    document.getElementById('recent').innerHTML = `<li class="text-error">${message}</li>`;

    // Reset overview metrics
    document.getElementById('total-files').textContent = '--';
    document.getElementById('duplicate-count').textContent = '--';
    document.getElementById('category-count').textContent = '--';
    document.getElementById('storage-size').textContent = '--';
}

// -----------------------------
// INITIALIZE
// -----------------------------
document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM loaded, checking Chart.js...');

    // Test API connectivity
    fetch(API + '/categories')
        .then(response => {
            console.log('API test response:', response.status);
            return response.json();
        })
        .then(data => console.log('API test data:', data))
        .catch(error => console.error('API test failed:', error));

    // Check if Chart.js is loaded
    if (typeof Chart === 'undefined') {
        console.error('Chart.js not loaded!');
        showError('Chart.js library not loaded. Please check your internet connection.');
        return;
    }

    console.log('Chart.js loaded successfully, version:', Chart.version);

    // Check if canvas elements exist
    const categoriesCanvas = document.getElementById('categoriesChart');
    const activityCanvas = document.getElementById('activityChart');
    const fileTypesCanvas = document.getElementById('fileTypesChart');

    console.log('Canvas elements found:', {
        categories: !!categoriesCanvas,
        activity: !!activityCanvas,
        fileTypes: !!fileTypesCanvas
    });

    loadDashboard();

    // Auto-refresh every 30 seconds
    setInterval(loadDashboard, 30000);
});