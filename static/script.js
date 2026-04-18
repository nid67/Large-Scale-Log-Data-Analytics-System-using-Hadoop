/**
 * JavaScript for Log Data Analytics Dashboard
 * Handles Chart.js visualization and data display
 */

// Wait for DOM to be fully loaded
document.addEventListener('DOMContentLoaded', function() {
    console.log('Dashboard initializing...');
    
    // Check if chart data is available
    if (typeof chartData === 'undefined' || !chartData) {
        console.error('Chart data not available');
        return;
    }
    
    console.log('Chart data received:', chartData);
    
    // Initialize charts
    initializeTopIPsChart();
    initializeStatusCodeChart();
    populateTopIPsTable();
    
    console.log('Dashboard initialized successfully!');
});


/**
 * Initialize Top IPs Bar Chart
 */
function initializeTopIPsChart() {
    const ctx = document.getElementById('topIPsChart');
    if (!ctx) {
        console.error('topIPsChart canvas not found');
        return;
    }
    
    // Get data from chartData object
    let labels = chartData.top_ips_labels || [];
    let data = chartData.top_ips_data || [];
    
    console.log('Top IPs labels:', labels);
    console.log('Top IPs data:', data);
    
    // Ensure data is numeric
    data = data.map(d => parseInt(d) || 0);
    labels = labels.map(l => String(l));
    
    if (labels.length === 0 || data.length === 0) {
        console.warn('No IP data available');
        return;
    }
    
    // Generate colors for bars
    const colors = generateColors(labels.length);
    
    console.log('Creating Top IPs chart with:', {
        labelCount: labels.length,
        dataCount: data.length,
        firstLabel: labels[0],
        firstData: data[0]
    });
    
    try {
        const topIPsChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Number of Requests',
                    data: data,
                    backgroundColor: colors,
                    borderColor: colors.map(c => c.replace('0.6', '1')),
                    borderWidth: 2,
                    borderRadius: 8,
                    hoverBackgroundColor: colors.map(c => c.replace('0.6', '0.8'))
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true,
                indexAxis: 'y',
                plugins: {
                    legend: {
                        display: true,
                        labels: {
                            font: {
                                size: 12,
                                weight: 'bold'
                            }
                        }
                    },
                    title: {
                        display: false
                    }
                },
                scales: {
                    x: {
                        beginAtZero: true,
                        grid: {
                            color: 'rgba(0, 0, 0, 0.1)'
                        },
                        ticks: {
                            font: {
                                size: 11
                            }
                        }
                    },
                    y: {
                        grid: {
                            display: false
                        },
                        ticks: {
                            font: {
                                size: 11
                            }
                        }
                    }
                }
            }
        });
        console.log('Top IPs chart created successfully');
    } catch (error) {
        console.error('Error creating Top IPs chart:', error);
    }
}


/**
 * Initialize Status Code Distribution Chart
 */
function initializeStatusCodeChart() {
    const ctx = document.getElementById('statusCodeChart');
    if (!ctx) {
        console.error('statusCodeChart canvas not found');
        return;
    }
    
    // Get data from chartData object
    let labels = chartData.status_labels || [];
    let data = chartData.status_data || [];
    
    console.log('Status chart labels:', labels);
    console.log('Status chart data:', data);
    
    // If no data, show placeholder
    if (labels.length === 0 || data.length === 0) {
        console.warn('No status code data available - using sample data');
        labels = ['200', '404', '500', '302'];
        data = [70, 15, 10, 5];
    }
    
    // Ensure data is numeric
    data = data.map(d => parseInt(d) || 0);
    labels = labels.map(l => String(l));
    
    // Generate colors for pie chart
    const colors = generateColors(labels.length, true);
    
    console.log('Creating status code chart with:', {labels, data, colors});
    
    try {
        const statusCodeChart = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: labels.map(status => `Status: ${status}`),
                datasets: [{
                    label: 'Request Count',
                    data: data,
                    backgroundColor: colors,
                    borderColor: '#fff',
                    borderWidth: 2,
                    hoverOffset: 10
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            font: {
                                size: 12,
                                weight: 'bold'
                            },
                            padding: 15
                        }
                    },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                const total = context.dataset.data.reduce((a, b) => a + b, 0);
                                const percentage = ((context.parsed / total) * 100).toFixed(1);
                                return `Requests: ${context.parsed} (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        });
        console.log('Status code chart created successfully');
    } catch (error) {
        console.error('Error creating status code chart:', error);
    }
}


/**
 * Populate Top IPs Table
 */
function populateTopIPsTable() {
    const tableBody = document.getElementById('topIPsTable');
    if (!tableBody) {
        console.error('topIPsTable not found');
        return;
    }
    
    // Clear existing rows
    tableBody.innerHTML = '';
    
    // Get data
    const ips = chartData.top_ips_labels || [];
    const counts = chartData.top_ips_data || [];
    const totalRequests = chartData.total_requests || 0;
    
    if (ips.length === 0) {
        tableBody.innerHTML = '<tr><td colspan="4" style="text-align: center; padding: 20px;">No data available</td></tr>';
        return;
    }
    
    // Calculate total for percentage calculation
    const totalFromTop10 = counts.reduce((a, b) => a + b, 0);
    
    // Populate table rows
    ips.forEach((ip, index) => {
        const count = counts[index];
        const percentage = ((count / totalFromTop10) * 100).toFixed(2);
        
        const row = document.createElement('tr');
        row.innerHTML = `
            <td class="rank">${index + 1}</td>
            <td><code>${escapeHtml(ip)}</code></td>
            <td>${count.toLocaleString()}</td>
            <td class="percentage">${percentage}%</td>
        `;
        tableBody.appendChild(row);
    });
    
    console.log('Top IPs table populated');
}


/**
 * Generate color palette
 * @param {number} count - Number of colors needed
 * @param {boolean} solid - Use solid colors instead of semi-transparent
 * @returns {array} Array of color strings
 */
function generateColors(count, solid = false) {
    const baseColors = [
        { hex: '#667eea', rgb: 'rgb(102, 126, 234)' },
        { hex: '#764ba2', rgb: 'rgb(118, 75, 162)' },
        { hex: '#f093fb', rgb: 'rgb(240, 147, 251)' },
        { hex: '#4facfe', rgb: 'rgb(79, 172, 254)' },
        { hex: '#00f2fe', rgb: 'rgb(0, 242, 254)' },
        { hex: '#43e97b', rgb: 'rgb(67, 233, 123)' },
        { hex: '#fa709a', rgb: 'rgb(250, 112, 154)' },
        { hex: '#fee140', rgb: 'rgb(254, 225, 64)' },
        { hex: '#30cfd0', rgb: 'rgb(48, 207, 208)' },
        { hex: '#330867', rgb: 'rgb(51, 8, 103)' }
    ];
    
    let result = [];
    for (let i = 0; i < count; i++) {
        const color = baseColors[i % baseColors.length];
        if (solid) {
            result.push(color.hex);
        } else {
            // Use rgba with 0.6 opacity (or 60% opacity)
            result.push(color.hex + 'CC'); // CC in hex = 204/255 ≈ 0.8 opacity for better visibility
        }
    }
    
    return result;
}


/**
 * Escape HTML special characters (for security)
 * @param {string} text - Text to escape
 * @returns {string} Escaped text
 */
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}


/**
 * Log initialization messages (for debugging)
 */
console.log('%c Log Data Analytics Dashboard v1.0', 'color: #667eea; font-size: 14px; font-weight: bold;');
console.log('%c Ready to visualize log data!', 'color: #764ba2; font-size: 12px;');
