# Flask Backend - Main Application
from flask import Flask, render_template, jsonify
from data_loader import download_and_load_dataset, preprocess_data
from analysis import analyze_data, prepare_chart_data
import json
import os

# Initialize Flask app with explicit static and template folder configuration
app_dir = os.path.dirname(os.path.abspath(__file__))
app = Flask(
    __name__,
    static_folder=os.path.join(app_dir, 'static'),
    template_folder=os.path.join(app_dir, 'templates'),
    static_url_path='/static'
)

# Disable caching to prevent stale CSS/JS
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0
app.config['CACHE_TYPE'] = 'null'


# Add response headers to prevent caching
@app.after_request
def add_cache_headers(response):
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

# Global variables to store processed data
df = None
analysis_results = None
chart_data = None


def load_data():
    """
    Load and preprocess data when the app starts
    This runs only once before the first request
    """
    global df, analysis_results, chart_data
    
    # Skip if already loaded
    if df is not None:
        return
    
    print("\n" + "="*60)
    print("INITIALIZING LOG DATA ANALYTICS SYSTEM")
    print("="*60)
    
    # Step 1: Download and load dataset
    df = download_and_load_dataset()
    
    # Step 2: Preprocess data
    df = preprocess_data(df)
    
    # Step 3: Analyze data
    analysis_results = analyze_data(df)
    
    # Step 4: Prepare data for frontend visualization
    chart_data = prepare_chart_data(analysis_results)
    
    print("[SUCCESS] Data loading and analysis complete!")
    print("[INFO] Dashboard will load at http://127.0.0.1:5000/")


@app.route('/')
def dashboard():
    """
    Main dashboard route - Renders the index page
    Passes all analysis data to frontend
    """
    # Ensure data is loaded before rendering
    load_data()
    
    # Prepare data with proper formatting
    stats = analysis_results.get('statistics', {})
    
    return render_template(
        'index.html',
        chart_data=json.dumps(chart_data),
        total_requests=int(analysis_results.get('total_requests', 0)),
        total_unique_ips=int(stats.get('total_unique_ips', 0)),
        avg_requests=round(float(stats.get('avg_requests_per_ip', 0)), 2),
        max_requests=int(stats.get('max_requests_from_ip', 0))
    )


@app.route('/api/chart-data')
def get_chart_data():
    """
    API endpoint to get chart data as JSON
    Used by frontend if needed for dynamic updates
    """
    return jsonify(chart_data)


@app.route('/api/analysis-summary')
def get_analysis_summary():
    """
    API endpoint to get full analysis summary
    """
    summary = {
        'total_requests': analysis_results.get('total_requests', 0),
        'statistics': analysis_results.get('statistics', {}),
        'top_10_ips': analysis_results.get('top_10_ips', {}),
        'status_distribution': analysis_results.get('status_distribution', {})
    }
    return jsonify(summary)


if __name__ == '__main__':
    print("\n" + "="*60)
    print("Starting Log Data Analytics Web Application")
    print("="*60)
    print("\n[INFO] Loading data before serving...")
    
    # Manually call load_data since before_first_request might not work in newer Flask
    load_data()
    
    print("\n[SUCCESS] Starting Flask server...")
    print("[INFO] Open your browser and go to: http://127.0.0.1:5000/")
    print("[INFO] Press Ctrl+C to stop the server\n")
    
    # Run Flask development server
    app.run(debug=False, host='127.0.0.1', port=5000)
    
    print("\nLog Data Analysis Completed Successfully")
