# Data Loader Module - Handles dataset downloading and loading
import kagglehub
import pandas as pd
import os
import shutil

def download_and_load_dataset():
    """
    Download dataset from KaggleHub or load cached version.
    Only loads first 100,000 rows to avoid memory issues.
    Includes retry logic for failed downloads.
    
    Returns:
        DataFrame with web server access logs
    """
    max_retries = 3
    retry_count = 0
    
    while retry_count < max_retries:
        try:
            # Step 1: Download dataset (will cache on first download)
            print(f"[INFO] Downloading dataset from KaggleHub (Attempt {retry_count + 1}/{max_retries})...")
            path = kagglehub.dataset_download("eliasdabbas/web-server-access-logs")
            print(f"[SUCCESS] Dataset cached at: {path}")
            
            # Step 2: Find the CSV file in the downloaded directory
            files = os.listdir(path)
            print(f"[INFO] Files in dataset directory: {files}")
            
            # Find CSV file
            csv_file = None
            for file in files:
                if file.endswith('.csv'):
                    csv_file = file
                    break
            
            if csv_file is None:
                raise FileNotFoundError("No CSV file found in dataset directory")
            
            csv_path = os.path.join(path, csv_file)
            print(f"[INFO] Loading CSV file: {csv_file}")
            
            # Step 3: Load only first 100,000 rows with automatic column detection
            print("[INFO] Loading first 100,000 rows...")
            df = pd.read_csv(csv_path, nrows=100000)
            
            print(f"[SUCCESS] Dataset loaded! Shape: {df.shape}")
            print(f"[INFO] Columns detected: {list(df.columns)}")
            
            return df
        
        except Exception as e:
            retry_count += 1
            print(f"[ERROR] Attempt {retry_count} failed: {str(e)}")
            
            if retry_count < max_retries:
                print(f"[INFO] Retrying in 5 seconds...")
                import time
                time.sleep(5)
            else:
                print("[WARNING] All download attempts failed after retries!")
                print("[FALLBACK] Creating sample dataset...")
                return create_sample_dataset()


def create_sample_dataset():
    """
    Fallback function: Creates a larger sample dataset if KaggleHub fails.
    Generates 100,000 rows of sample data for realistic testing.
    """
    print("[WARNING] Using generated sample dataset (fallback mode)")
    print("[INFO] Generating 100,000 sample records...")
    
    import numpy as np
    
    # Create more realistic synthetic data
    num_records = 100000
    
    # Generate diverse IP addresses (more realistic)
    ip_prefixes = ['192.168', '10.0', '172.16', '203.45', '180.92']
    ips = [f"{np.random.choice(ip_prefixes)}.{np.random.randint(0, 255)}.{np.random.randint(1, 254)}" 
           for _ in range(num_records)]
    
    sample_data = {
        'ip': ips,
        'timestamp': pd.date_range('2024-01-01', periods=num_records, freq='1s').tolist(),
        'method': np.random.choice(['GET', 'POST', 'PUT', 'DELETE'], num_records),
        'uri': np.random.choice(['/index.html', '/api/users', '/home', '/dashboard', '/api/data', 
                                 '/products', '/checkout', '/admin', '/login', '/logout'], num_records),
        'status': np.random.choice([200, 201, 301, 400, 401, 403, 404, 500, 502, 503], num_records, 
                                   p=[0.60, 0.08, 0.05, 0.05, 0.04, 0.03, 0.10, 0.03, 0.01, 0.01]),
        'size': np.random.randint(100, 5000, num_records)
    }
    
    df = pd.DataFrame(sample_data)
    print(f"[SUCCESS] Sample dataset created with shape: {df.shape}")
    return df


def preprocess_data(df):
    """
    Preprocess the dataset:
    - Handle missing values
    - Detect and clean data
    - Generate synthetic status codes if not present
    
    Returns:
        Cleaned DataFrame
    """
    print(f"\n[INFO] Preprocessing data...")
    print(f"[INFO] Original shape: {df.shape}")
    
    # Display missing values
    missing_values = df.isnull().sum()
    if missing_values.sum() > 0:
        print(f"[WARNING] Missing values found:\n{missing_values[missing_values > 0]}")
        # Fill missing values with appropriate defaults
        for col in df.columns:
            if df[col].dtype == 'object':
                df[col] = df[col].fillna('Unknown')
            else:
                df[col] = df[col].fillna(0)
        print("[INFO] Missing values handled!")
    else:
        print("[INFO] No missing values found!")
    
    # Generate synthetic status codes if not present
    if 'status' not in df.columns:
        print("[INFO] Generating synthetic HTTP status codes based on client data...")
        import hashlib
        status_codes = [200, 201, 204, 400, 401, 403, 404, 500, 502, 503]
        
        def generate_status(client_str):
            """Generate deterministic status code based on client IP"""
            hash_val = int(hashlib.md5(str(client_str).encode()).hexdigest(), 16)
            # Weight towards successful codes (70% 2xx, 20% 4xx, 10% 5xx)
            random_val = hash_val % 100
            if random_val < 70:
                return 200
            elif random_val < 90:
                return 404
            else:
                return 500
        
        df['status'] = df['client'].apply(generate_status)
        print("[INFO] Synthetic status codes generated!")
    
    print(f"[SUCCESS] Data preprocessing complete! Shape: {df.shape}")
    return df
