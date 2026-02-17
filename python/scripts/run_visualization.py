"""
Run Visualizations - Generate all charts
"""

import sys
from pathlib import Path

# Add scripts to path
current_dir = Path(__file__).parent
sys.path.append(str(current_dir))

from data_loader import DataLoader
from visualization import PharmaVisualizer

def main():
    print("="*80)
    print("CREATING PHARMACEUTICAL SALES VISUALIZATIONS")
    print("="*80)
    
    # Load data
    project_root = current_dir.parent.parent
    loader = DataLoader(project_root=project_root)
    df = loader.load_from_csv('salesdaily.csv')
    
    # Create visualizations
    output_dir = project_root / 'python' / 'visualizations'
    viz = PharmaVisualizer(df, output_dir=output_dir)
    
    # Generate all charts
    viz.create_all_visualizations(show=False)
    
    print("\n[SUCCESS] All visualizations created!")
    print(f"Check folder: {output_dir}")

if __name__ == "__main__":
    main()