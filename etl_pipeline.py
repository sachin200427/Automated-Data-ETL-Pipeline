import pandas as pd
import sqlite3
import requests
from datetime import datetime

# Configuration Settings
DB_NAME = "company_warehouse.db"
TABLE_NAME = "processed_user_data"
API_URL = "https://jsonplaceholder.typicode.com/users"

def extract_data():
    """STEP 1: Ingest/Extract raw data from live API source"""
    print(f"[{datetime.now()}] Ingestion Started: Fetching raw data from API...")
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        raw_data = response.json()
        print(f"Successfully extracted {len(raw_data)} records.")
        return pd.DataFrame(raw_data)
    except Exception as e:
        print(f"CRITICAL ERROR during extraction: {e}")
        return None

def transform_data(df):
    """STEP 2: Clean and structure data (Data Engineering Layer)"""
    if df is None or df.empty:
        return None
    
    print(f"[{datetime.now()}] Transformation Started: Cleaning schema...")
    try:
        df['city'] = df['address'].apply(lambda x: x.get('city') if isinstance(x, dict) else None)
        df['company_name'] = df['company'].apply(lambda x: x.get('name') if isinstance(x, dict) else None)
        
        selected_columns = ['id', 'name', 'username', 'email', 'phone', 'website', 'city', 'company_name']
        df_cleaned = df[selected_columns].copy()
        
        df_cleaned['id'] = df_cleaned['id'].astype(int)
        df_cleaned['email'] = df_cleaned['email'].str.lower().str.strip()
        
        df_cleaned['processed_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        df_cleaned.drop_duplicates(subset=['id'], keep='last', inplace=True)
        
        print("Data transformation successful. Schema constraints enforced.")
        return df_cleaned
    except Exception as e:
        print(f"ERROR during transformation phase: {e}")
        return None

def load_data(df):
    """STEP 3: Relational Data Warehousing (Loading into SQL)"""
    if df is None or df.empty:
        print("Load aborted: No valid records to insert.")
        return
        
    print(f"[{datetime.now()}] Load Phase Started: Writing to Database...")
    try:
        conn = sqlite3.connect(DB_NAME)
        df.to_sql(TABLE_NAME, conn, if_exists='append', index=False)
        
        cursor = conn.cursor()
        cursor.execute(f"SELECT COUNT(*) FROM {TABLE_NAME}")
        total_rows = cursor.fetchone()[0]
        conn.close()
        
        print(f"Data Successfully Synchronized! Current warehouse volume: {total_rows} rows.")
    except Exception as e:
        print(f"DATABASE TRANSACTION ERROR: Unable to load data: {e}")

if __name__ == "__main__":
    print("--- INITIATING END-TO-END DATA ENGINEERING ETL PIPELINE ---")
    raw_df = extract_data()
    cleaned_df = transform_data(raw_df)
    load_data(cleaned_df)
    print("--- PIPELINE CYCLE EXECUTION COMPLETED ---")