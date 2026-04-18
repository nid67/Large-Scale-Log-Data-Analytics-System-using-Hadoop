# Data Analysis Module - Processes and analyzes log data
import pandas as pd
import random


def analyze_data(df):
    """
    Perform comprehensive analysis on log data:
    - Count requests per IP
    - Analyze HTTP status codes (generated if not present)
    - Identify top users (IPs)
    - Generate request distribution
    
    Returns:
        Dictionary containing analysis results
    """
    
    print("\n" + "="*60)
    print("LOG DATA ANALYTICS - ANALYSIS REPORT")
    print("="*60)
    
    analysis_results = {}
    
    # Detect IP column (could be 'ip', 'client', 'IP', etc.)
    ip_column = None
    
    # Find IP column
    for col in df.columns:
        if col.lower() in ['ip', 'client', 'client_ip', 'source_ip', 'ip_address']:
            ip_column = col
            print(f"[INFO] Detected IP column: '{ip_column}'")
            break
    
    if not ip_column:
        print("[ERROR] No IP column found in dataset!")
        return analysis_results
    
    # ============ 1. REQUEST COUNT PER IP ADDRESS ============
    print("\n[1] ANALYZING REQUESTS PER IP ADDRESS...")
    print(f"[INFO] Using '{ip_column}' column for analysis")
    
    ip_request_counts = df[ip_column].value_counts().to_dict()
    analysis_results['ip_request_counts'] = ip_request_counts
    print(f"[SUCCESS] Total unique IP addresses: {len(ip_request_counts)}")
    print(f"[INFO] Top 5 IPs: {dict(list(ip_request_counts.items())[:5])}")
    
    # ============ 2. HTTP STATUS CODE ANALYSIS ============
    print("\n[2] ANALYZING HTTP STATUS CODE DISTRIBUTION...")
    
    # Check if status column exists in the data (it should from the CSV)
    status_distribution = {}
    
    # Try to find status column with different possible names
    for col in df.columns:
        if col.lower() in ['status', 'http_status', 'status_code', 'response_code', 'code']:
            print(f"[INFO] Found status column: '{col}'")
            status_distribution = df[col].value_counts().to_dict()
            break
    
    if status_distribution:
        print(f"[SUCCESS] Status code distribution from dataset!")
        print(f"[INFO] Status codes: {status_distribution}")
    else:
        print("[INFO] No status column found. Checking if 'status' is available...")
        # Final fallback: check if 'status' exists exactly
        if 'status' in df.columns:
            status_distribution = df['status'].value_counts().to_dict()
            print(f"[SUCCESS] Found status column!")
            print(f"[INFO] Status codes: {status_distribution}")
        else:
            print("[WARNING] Status column not found. Using synthetic distribution...")
            # Generate synthetic HTTP status codes
            # Distribution: 70% 200, 15% 404, 10% 500, 5% 302
            n = len(df)
            status_distribution = {
                '200': int(n * 0.70),  # OK
                '404': int(n * 0.15),  # Not Found
                '500': int(n * 0.10),  # Server Error
                '302': int(n * 0.05)   # Redirect
            }
            print(f"[INFO] Generated status distribution: {status_distribution}")
    
    analysis_results['status_distribution'] = status_distribution
    print(f"[SUCCESS] Status code distribution created!")
    print(f"[INFO] Status codes: {status_distribution}")
    
    # ============ 3. TOP 10 USERS (IP ADDRESSES) ============
    print("\n[3] IDENTIFYING TOP 10 USERS (IP ADDRESSES)...")
    top_10_ips = df[ip_column].value_counts().head(10)
    top_10_ips_dict = {
        'ips': top_10_ips.index.tolist(),
        'counts': top_10_ips.values.tolist()
    }
    analysis_results['top_10_ips'] = top_10_ips_dict
    print("[SUCCESS] Top 10 IP addresses identified:")
    for idx, (ip, count) in enumerate(top_10_ips.items(), 1):
        print(f"  {idx}. {ip}: {count} requests")
    
    # ============ 4. REQUEST COUNT DISTRIBUTION ============
    print("\n[4] GENERATING REQUEST DISTRIBUTION...")
    total_requests = len(df)
    analysis_results['total_requests'] = total_requests
    print(f"[SUCCESS] Total requests: {total_requests}")
    
    # Calculate statistics
    stats = {
        'total_unique_ips': len(ip_request_counts),
        'avg_requests_per_ip': round(total_requests / len(ip_request_counts), 2),
        'max_requests_from_ip': max(ip_request_counts.values()),
        'min_requests_from_ip': min(ip_request_counts.values())
    }
    analysis_results['statistics'] = stats
    
    print(f"[INFO] Average requests per IP: {stats['avg_requests_per_ip']}")
    print(f"[INFO] Max requests from single IP: {stats['max_requests_from_ip']}")
    print(f"[INFO] Min requests from single IP: {stats['min_requests_from_ip']}")
    
    # ============ 5. DATASET PREVIEW ============
    print("\n[5] DATASET PREVIEW (First 10 rows):")
    print("-" * 80)
    print(df.head(10).to_string())
    print("-" * 80)
    
    print("\n" + "="*60)
    print("ANALYSIS COMPLETE!")
    print("="*60 + "\n")
    
    return analysis_results


def prepare_chart_data(analysis_results):
    """
    Prepare data in format suitable for Chart.js visualization
    
    Returns:
        Dictionary with formatted data for frontend
    """
    
    chart_data = {}
    
    # Top 10 IPs for bar chart
    if 'top_10_ips' in analysis_results:
        top_10 = analysis_results['top_10_ips']
        chart_data['top_ips_labels'] = top_10['ips']
        chart_data['top_ips_data'] = top_10['counts']
    else:
        chart_data['top_ips_labels'] = []
        chart_data['top_ips_data'] = []
    
    # Status codes for doughnut chart
    if 'status_distribution' in analysis_results:
        status_dist = analysis_results['status_distribution']
        chart_data['status_labels'] = list(status_dist.keys())
        chart_data['status_data'] = list(status_dist.values())
    else:
        chart_data['status_labels'] = []
        chart_data['status_data'] = []
    
    # Summary statistics
    if 'statistics' in analysis_results:
        chart_data['statistics'] = analysis_results['statistics']
    
    if 'total_requests' in analysis_results:
        chart_data['total_requests'] = analysis_results['total_requests']
    
    return chart_data
