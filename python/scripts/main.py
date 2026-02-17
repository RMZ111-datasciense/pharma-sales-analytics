"""
Main Analysis Script - Pharmaceutical Sales Analytics
======================================================
This script runs the complete analysis pipeline.

Author: Your Name
Date: February 2026
"""

import sys
from pathlib import Path

# Add scripts directory to path
current_dir = Path(__file__).parent
scripts_dir = current_dir.parent / 'scripts'
sys.path.append(str(scripts_dir))

# Import our modules
from data_loader import DataLoader
from eda import PharmaEDA

def main():
    """Run complete analysis"""
    
    print("="*80)
    print("PHARMACEUTICAL SALES ANALYTICS - COMPLETE ANALYSIS")
    print("="*80)
    
    # Step 1: Load Data
    print("\n" + "="*80)
    print("STEP 1: LOADING DATA")
    print("="*80)
    
    # Initialize loader (project root is 2 levels up from scripts)
    project_root = current_dir.parent.parent
    loader = DataLoader(project_root=project_root)
    
    # Load from CSV
    try:
        df = loader.load_from_csv('salesdaily.csv')
        loader.get_data_info(df)
    except FileNotFoundError as e:
        print(f"\n[ERROR] {e}")
        print("\n[INFO] Make sure 'salesdaily.csv' is in the 'data/raw/' folder!")
        return
    
    # Step 2: Run EDA
    print("\n" + "="*80)
    print("STEP 2: EXPLORATORY DATA ANALYSIS")
    print("="*80)
    
    # Initialize EDA
    eda = PharmaEDA(df)
    
    # Run all analyses
    print("\n[INFO] Running Basic Statistics...")
    category_stats = eda.basic_statistics()
    
    print("\n[INFO] Running Temporal Analysis...")
    yearly_sales, monthly_avg, weekday_avg = eda.temporal_analysis()
    
    print("\n[INFO] Running Seasonal Analysis...")
    seasonal_sales = eda.seasonal_analysis()
    
    print("\n[INFO] Finding Top Performing Days...")
    top_days = eda.top_performing_days(n=10)
    
    print("\n[INFO] Running Correlation Analysis...")
    corr_matrix = eda.correlation_analysis()
    
    print("\n[INFO] Generating Executive Summary...")
    eda.generate_summary_report()
    
    # Final message
    print("\n" + "="*80)
    print("[SUCCESS] ANALYSIS COMPLETE!")
    print("="*80)
    print("\nNext steps:")
    print("1. Check the analysis results above")
    print("2. Run visualization.py to create charts")
    print("3. Open Jupyter Notebook for interactive analysis")
    print("\n" + "="*80)

if __name__ == "__main__":
    main()