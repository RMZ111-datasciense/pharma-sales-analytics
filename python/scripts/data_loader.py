"""
Data Loader for Pharmaceutical Sales Analytics
"""

import pandas as pd
from pathlib import Path

class DataLoader:
    """Load pharmaceutical sales data from various sources"""
    
    def __init__(self, project_root=None):
        if project_root is None:
            self.project_root = Path(__file__).parent.parent.parent
        else:
            self.project_root = Path(project_root)
        
        self.raw_data_path = self.project_root / 'data' / 'raw'
        self.processed_data_path = self.project_root / 'data' / 'processed'
        
        print(f"Project root: {self.project_root}")
        print(f"Looking for data in: {self.raw_data_path}")
        
    def load_from_csv(self, filename='salesdaily.csv'):
        filepath = self.raw_data_path / filename
        
        if not filepath.exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        
        print(f"\nLoading data from {filepath}...")
        df = pd.read_csv(filepath)
        
        if 'datum' in df.columns:
            df['datum'] = pd.to_datetime(df['datum'])
        
        print(f"[OK] Loaded {len(df):,} rows and {len(df.columns)} columns")
        return df
    
    def get_data_info(self, df):
        print("\n" + "="*60)
        print("DATASET INFORMATION")
        print("="*60)
        print(f"\nShape: {df.shape[0]:,} rows x {df.shape[1]} columns")
        
        if 'datum' in df.columns:
            print(f"Date range: {df['datum'].min()} to {df['datum'].max()}")
            print(f"Total days: {(df['datum'].max() - df['datum'].min()).days}")
        
        print("\n" + "-"*60)
        print("COLUMNS:")
        print("-"*60)
        for col in df.columns:
            print(f"  - {col}: {df[col].dtype}")
        
        print("\n" + "-"*60)
        print("MISSING VALUES:")
        print("-"*60)
        missing = df.isnull().sum()
        if missing.sum() == 0:
            print("  [OK] No missing values!")
        else:
            print(missing[missing > 0])
        
        print("\n" + "-"*60)
        print("SAMPLE DATA (first 5 rows):")
        print("-"*60)
        print(df.head())


if __name__ == "__main__":
    print("="*60)
    print("TESTING DATA LOADER")
    print("="*60)
    
    loader = DataLoader()
    
    try:
        df = loader.load_from_csv('salesdaily.csv')
        loader.get_data_info(df)
        print("\n[SUCCESS] Data loader test successful!")
    except Exception as e:
        print(f"\n[ERROR] {e}")
        print("\nMake sure salesdaily.csv is in data/raw/ folder!")