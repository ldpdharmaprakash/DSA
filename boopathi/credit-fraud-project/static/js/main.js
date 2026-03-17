// document.getElementById('upload-form').addEventListener('submit', async (e) => {
//   e.preventDefault();
//   const fileInput = document.getElementById('file');
//   const file = fileInput.files[0];
//   if (!file) return alert("Choose a CSV file first.");

//   const formData = new FormData();
//   formData.append('file', file);

//   document.getElementById('error').style.display = 'none';
//   document.getElementById('summary').style.display = 'none';
//   document.getElementById('results').style.display = 'none';

//   try {
//     const resp = await fetch('/predict', {
//       method: 'POST',
//       body: formData
//     });
//     if (!resp.ok) {
//       const err = await resp.json();
//       throw new Error(err.error || 'Prediction failed');
//     }
//     const data = await resp.json();
    
//     // show summary
//     const s = data.summary;
//     const summaryDiv = document.getElementById('summary');
//     summaryDiv.style.display = 'block';
//     summaryDiv.innerHTML = `<strong>Total rows:</strong> ${s.total_rows} &nbsp;&nbsp; <strong>Predicted frauds:</strong> ${s.predicted_fraud_count}`;

//     // show table
//     const preds = data.predictions;
//     if (preds.length === 0) {
//       document.getElementById('pred-body').innerHTML = '<tr><td>No rows</td></tr>';
//       document.getElementById('results').style.display = 'block';
//       return;
//     }
//     const head = document.getElementById('pred-head');
//     const body = document.getElementById('pred-body');
//     head.innerHTML = "";
//     body.innerHTML = "";

//     // create header from keys
//     const keys = Object.keys(preds[0]);
//     head.innerHTML = '<tr>' + keys.map(k => `<th>${k}</th>`).join('') + '</tr>';
//     body.innerHTML = preds.map(row => {
//       return '<tr>' + keys.map(k => `<td>${(row[k] === null || row[k] === undefined) ? '' : row[k]}</td>`).join('') + '</tr>';
//     }).join('');

//     document.getElementById('results').style.display = 'block';

//   } catch (err) {
//     document.getElementById('error').style.display = 'block';
//     document.getElementById('error').innerText = err.message || String(err);
//   }
// });


document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('upload-form');
    const fileInput = document.getElementById('file');
    const fileLabel = document.querySelector('.file-label span');
    const resultsContainer = document.getElementById('results');
    const summaryContainer = document.getElementById('summary');
    const errorContainer = document.getElementById('error');
    const exportBtn = document.getElementById('export-csv');

    // Update file label when file is selected
    fileInput.addEventListener('change', (e) => {
        const fileName = e.target.files[0]?.name || 'Choose CSV File';
        fileLabel.textContent = fileName;
    });

    // Form submission
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const file = fileInput.files[0];
        
        if (!file) {
            showError('Please select a file to upload');
            return;
        }

        const formData = new FormData();
        formData.append('file', file);

        // Show loading state
        const submitBtn = form.querySelector('button[type="submit"]');
        const originalBtnText = submitBtn.innerHTML;
        submitBtn.innerHTML = '<span>Analyzing...</span><div class="spinner"></div>';
        submitBtn.disabled = true;

        // Hide previous results/errors
        resultsContainer.style.display = 'none';
        errorContainer.style.display = 'none';

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.error || 'Prediction failed');
            }

            const data = await response.json();
            displayResults(data);
            
        } catch (error) {
            showError(error.message || 'An error occurred while processing your request');
        } finally {
            // Reset button state
            submitBtn.innerHTML = originalBtnText;
            submitBtn.disabled = false;
        }
    });

    // Export results to CSV
    exportBtn?.addEventListener('click', () => {
        const table = document.getElementById('pred-table');
        const rows = table.querySelectorAll('tr');
        let csv = [];
        
        // Get headers
        const headers = [];
        table.querySelectorAll('th').forEach(header => {
            headers.push(`"${header.textContent}"`);
        });
        csv.push(headers.join(','));

        // Get data rows
        rows.forEach(row => {
            const rowData = [];
            row.querySelectorAll('td').forEach(cell => {
                rowData.push(`"${cell.textContent}"`);
            });
            if (rowData.length > 0) {
                csv.push(rowData.join(','));
            }
        });

        // Create download link
        const csvContent = 'data:text/csv;charset=utf-8,' + csv.join('\n');
        const encodedUri = encodeURI(csvContent);
        const link = document.createElement('a');
        link.setAttribute('href', encodedUri);
        link.setAttribute('download', 'fraud_detection_results.csv');
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
    });

    function displayResults(data) {
        // Update summary
        const { summary, predictions } = data;
        updateSummary(summary);

        // Show results container
        resultsContainer.style.display = 'block';
        
        // Clear previous results
        const tableHead = document.getElementById('pred-head');
        const tableBody = document.getElementById('pred-body');
        tableHead.innerHTML = '';
        tableBody.innerHTML = '';

        if (predictions.length === 0) {
            const row = document.createElement('tr');
            row.innerHTML = '<td colspan="100%" style="text-align: center; padding: 2rem;">No data available</td>';
            tableBody.appendChild(row);
            return;
        }

        // Create table header
        const headerRow = document.createElement('tr');
        Object.keys(predictions[0]).forEach(key => {
            const th = document.createElement('th');
            th.textContent = formatHeader(key);
            headerRow.appendChild(th);
        });
        tableHead.appendChild(headerRow);

        // Create table rows
        predictions.forEach((row, index) => {
            const tr = document.createElement('tr');
            if (row.predicted_class === 1) {
                tr.classList.add('fraud');
            }
            
            // Add animation delay
            tr.style.animationDelay = `${index * 0.05}s`;
            
            Object.values(row).forEach((value, i) => {
                const td = document.createElement('td');
                
                // Format values based on their type
                if (typeof value === 'number') {
                    if (Number.isInteger(value)) {
                        td.textContent = value;
                    } else {
                        td.textContent = value.toFixed(4);
                    }
                } else {
                    td.textContent = value;
                }
                
                // Highlight fraud probability
                if (Object.keys(row)[i] === 'fraud_probability') {
                    const prob = parseFloat(value);
                    td.innerHTML = `<span class="probability" style="color: ${
                        prob > 0.7 ? '#ef4444' : prob > 0.3 ? '#f59e0b' : '#10b981'
                    }">${(prob * 100).toFixed(2)}%</span>`;
                }
                
                tr.appendChild(td);
            });
            
            tableBody.appendChild(tr);
        });

        // Scroll to results
        resultsContainer.scrollIntoView({ behavior: 'smooth' });
    }

    function updateSummary(summary) {
        if (!summary) return;
        
        summaryContainer.style.display = 'block';
        summaryContainer.innerHTML = `
            <h3>Analysis Summary</h3>
            <div class="summary-stats">
                <div class="stat">
                    <span class="stat-value">${summary.total_rows}</span>
                    <span class="stat-label">Total Transactions</span>
                </div>
                <div class="stat fraud-stat">
                    <span class="stat-value">${summary.predicted_fraud_count}</span>
                    <span class="stat-label">Potential Frauds</span>
                </div>
                <div class="stat">
                    <span class="stat-value">${((summary.predicted_fraud_count / summary.total_rows) * 100).toFixed(2)}%</span>
                    <span class="stat-label">Fraud Rate</span>
                </div>
            </div>
        `;
    }

    function showError(message) {
        errorContainer.textContent = message;
        errorContainer.style.display = 'block';
        errorContainer.scrollIntoView({ behavior: 'smooth' });
    }

    function formatHeader(header) {
        // Convert snake_case to Title Case
        return header
            .split('_')
            .map(word => word.charAt(0).toUpperCase() + word.slice(1))
            .join(' ');
    }
});