# Log Data Analytics System - Web Application

## Overview
**Large-Scale Log Data Analytics System using Hadoop (Simulated using Python)** - A web-based application for analyzing web server access logs using Python, Flask, and Chart.js.

---

## Project Structure
```
project/
├── app.py                 # Flask backend application
├── data_loader.py         # Dataset handling and loading
├── analysis.py            # Data analysis module
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main dashboard page
└── static/
    ├── style.css         # Dashboard styling
    └── script.js         # Chart.js visualizations
```

---

## Features
✅ **Automatic Dataset Download** - Uses KaggleHub to download web server logs
✅ **Large-Scale Data Handling** - Loads 100,000 rows (manages 3.3GB dataset efficiently)
✅ **Comprehensive Analysis** - Analyzes requests, status codes, and IP patterns
✅ **Interactive Visualizations** - Bar charts and doughnut charts using Chart.js
✅ **Responsive Dashboard** - Beautiful UI with statistics and data tables
✅ **Error Handling** - Fallback to sample dataset if download fails
✅ **Beginner-Friendly** - Clean, well-commented code for learning

---

## Installation

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

**Note:** If you haven't configured KaggleHub credentials:
- Download from [https://www.kaggle.com/settings/account](https://www.kaggle.com/settings/account)
- Place credentials at: `~/.kaggle/kaggle.json`
- Or run the application - it will use the fallback sample dataset

### 2. Required Packages
- **flask** - Web framework
- **pandas** - Data manipulation
- **kagglehub** - Dataset downloading
- **matplotlib** - (optional, for potential export features)

---

## Running the Application

### Start the Application
```bash
python app.py
```

### Expected Output
```
============================================================
Starting Log Data Analytics Web Application
============================================================

[INFO] Loading data before serving...
[INFO] Downloading dataset from KaggleHub...
[SUCCESS] Dataset cached at: ...
[INFO] Loading first 100,000 rows...
[SUCCESS] Dataset loaded! Shape: (100000, 6)
...
[SUCCESS] Starting Flask server...
[INFO] Open your browser and go to: http://127.0.0.1:5000/
[INFO] Press Ctrl+C to stop the server

Log Data Analysis Completed Successfully
```

### Open Dashboard
Navigate to: **http://127.0.0.1:5000/**

---

## Dashboard Features

### 📊 Summary Statistics
- **Total Requests** - Count of all requests in dataset
- **Unique IP Addresses** - Number of distinct IP sources
- **Avg Requests/IP** - Average requests per IP address
- **Max Requests/IP** - Highest requests from single IP

### 📈 Visualizations
1. **Top 10 IP Addresses** - Horizontal bar chart showing request distribution
2. **Status Code Distribution** - Doughnut chart showing HTTP status codes

### 📋 Data Table
- Top 10 IP addresses with detailed information
- Request counts and percentages
- Clean, sortable format

---

## Data Flow

```
KaggleHub Dataset
       ↓
data_loader.py (Load 100K rows)
       ↓
analysis.py (Process & Analyze)
       ↓
app.py (Flask Backend)
       ↓
templates/index.html (Dashboard)
       ↓
static/script.js + Chart.js (Visualization)
```

---

## Analysis Performed

### Requests Per IP Address
- Counts total requests from each unique IP
- Identifies top 10 requesting IPs
- Calculates statistics (avg, min, max)

### HTTP Status Codes
- Distribution of status codes (200, 404, 500, etc.)
- Percentage breakdown by code
- Visual representation in doughnut chart

### Dataset Insights
- Dataset preview (first 10 rows)
- Missing value detection and handling
- Data quality assessment

---

## Customization

### Change Dataset
Edit in `data_loader.py`:
```python
path = kagglehub.dataset_download("your-dataset-name")
```

### Modify Number of Rows
Edit in `data_loader.py`:
```python
df = pd.read_csv(csv_path, nrows=100000)  # Change this value
```

### Customize Dashboard
Edit in `templates/index.html`:
- Add more statistics cards
- Modify layout and sections

### Change Styling
Edit in `static/style.css`:
- Modify colors, fonts, spacing
- Responsive breakpoints

---

## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'flask'`
**Solution:** Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: KaggleHub Download Fails
**Solution:** Application automatically uses sample dataset (fallback mode)
```
Check terminal output: "[FALLBACK] Creating sample dataset..."
```

### Issue: Port 5000 Already in Use
**Solution:** Edit in `app.py`
```python
app.run(debug=False, host='127.0.0.1', port=5001)  # Change port number
```

### Issue: Dashboard Not Loading
**Solution:** 
1. Check Flask server is running in terminal
2. Clear browser cache (Ctrl+Shift+R)
3. Check browser console for errors (F12)

---

## File Descriptions

### `app.py`
Main Flask application with routes:
- `/` - Dashboard page
- `/api/chart-data` - Chart data endpoint
- `/api/analysis-summary` - Analysis summary endpoint

### `data_loader.py`
Handles dataset operations:
- Download from KaggleHub
- Load CSV with automatic column detection
- Handle missing values
- Fallback to sample dataset

### `analysis.py`
Performs data analysis:
- Request count per IP
- Status code analysis
- Top 10 users identification
- Statistics calculation
- Data preparation for frontend

### `templates/index.html`
Main dashboard HTML:
- Statistics cards display
- Chart containers
- Data table
- Responsive layout

### `static/style.css`
Dashboard styling:
- Modern gradient design
- Responsive grid layout
- Card animations
- Mobile optimization

### `static/script.js`
Frontend visualization:
- Chart.js initialization
- Data rendering
- Table population
- Color generation
- HTML escaping for security

---

## System Requirements

- **Python 3.8+**
- **4GB RAM** (for 100K rows)
- **Internet connection** (for first-time KaggleHub download)
- **Modern web browser** (Chrome, Firefox, Edge, Safari)

---

## Performance Metrics

- **Dataset Size:** 100,000 rows
- **Processing Time:** ~10-15 seconds
- **Memory Usage:** ~200-300 MB
- **Dashboard Load Time:** < 2 seconds

---

## Credits

- **Dataset:** eliasdabbas/web-server-access-logs (Kaggle)
- **Technologies:** Python, Flask, pandas, Chart.js
- **Purpose:** College Data Analytics Mini Project

---

## License

This project is for educational purposes.

---

## Support

For issues or questions:
1. Check terminal output for error messages
2. Review code comments in each file
3. Check browser console (F12) for frontend errors

---

**Happy Analyzing! 📊**

---

*Last Updated: 2026*
