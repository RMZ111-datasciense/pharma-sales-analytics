"""
Exploratory Data Analysis (EDA) for Pharmaceutical Sales
"""

import pandas as pd
import numpy as np
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

class PharmaEDA:
    """Exploratory Data Analysis for Pharmaceutical Sales"""
    
    def __init__(self, df):
        self.df = df.copy()
        # KATTA HARFLAR - CSV fayldagi kabi!
        self.drug_columns = ['M01AB', 'M01AE', 'N02BA', 'N02BE', 'N05B', 'N05C', 'R03', 'R06']
        
        self.drug_names = {
            'M01AB': 'Anti-inflammatory (Acetic acid)',
            'M01AE': 'Anti-inflammatory (Propionic acid)',
            'N02BA': 'Analgesics (Salicylic acid)',
            'N02BE': 'Analgesics (Paracetamol)',
            'N05B': 'Anxiolytics',
            'N05C': 'Hypnotics',
            'R03': 'Respiratory',
            'R06': 'Antihistamines'
        }
        
        if 'datum' in self.df.columns:
            self.df['datum'] = pd.to_datetime(self.df['datum'])
        
        self.df['total_sales'] = self.df[self.drug_columns].sum(axis=1)
        
    def basic_statistics(self):
        print("\n" + "="*80)
        print("BASIC STATISTICS")
        print("="*80)
        
        print("\n[OVERALL SALES STATISTICS]")
        print("-"*80)
        print(f"Total Sales (All Categories): {self.df['total_sales'].sum():,.2f}")
        print(f"Average Daily Sales: {self.df['total_sales'].mean():,.2f}")
        print(f"Median Daily Sales: {self.df['total_sales'].median():,.2f}")
        print(f"Std Deviation: {self.df['total_sales'].std():,.2f}")
        print(f"Max Daily Sales: {self.df['total_sales'].max():,.2f}")
        print(f"Min Daily Sales: {self.df['total_sales'].min():,.2f}")
        
        print("\n[SALES BY DRUG CATEGORY]")
        print("-"*80)
        category_sales = {}
        for col in self.drug_columns:
            total = self.df[col].sum()
            percentage = (total / self.df['total_sales'].sum()) * 100
            category_sales[self.drug_names[col]] = {
                'Total': total,
                'Percentage': percentage
            }
        
        sorted_categories = sorted(category_sales.items(), 
                                  key=lambda x: x[1]['Total'], 
                                  reverse=True)
        
        for i, (name, stats) in enumerate(sorted_categories, 1):
            print(f"{i}. {name:40s} | Total: {stats['Total']:>12,.2f} | Share: {stats['Percentage']:>6.2f}%")
        
        return category_sales
    
    def temporal_analysis(self):
        print("\n" + "="*80)
        print("TEMPORAL ANALYSIS")
        print("="*80)
        
        self.df['year'] = self.df['datum'].dt.year
        self.df['month'] = self.df['datum'].dt.month
        self.df['month_name'] = self.df['datum'].dt.strftime('%B')
        self.df['weekday'] = self.df['datum'].dt.day_name()
        self.df['quarter'] = self.df['datum'].dt.quarter
        
        print("\n[YEARLY SALES]")
        print("-"*80)
        yearly_sales = self.df.groupby('year')['total_sales'].agg(['sum', 'mean', 'count'])
        yearly_sales.columns = ['Total Sales', 'Avg Daily Sales', 'Number of Days']
        yearly_sales['YoY Growth %'] = yearly_sales['Total Sales'].pct_change() * 100
        print(yearly_sales.round(2))
        
        print("\n[MONTHLY SALES PATTERN]")
        print("-"*80)
        monthly_avg = self.df.groupby('month_name')['total_sales'].mean().round(2)
        month_order = ['January', 'February', 'March', 'April', 'May', 'June',
                      'July', 'August', 'September', 'October', 'November', 'December']
        monthly_avg = monthly_avg.reindex([m for m in month_order if m in monthly_avg.index])
        
        for month, avg_sales in monthly_avg.items():
            print(f"{month:12s}: {avg_sales:>10,.2f}")
        
        print("\n[WEEKDAY SALES PATTERN]")
        print("-"*80)
        weekday_avg = self.df.groupby('weekday')['total_sales'].mean().round(2)
        weekday_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        weekday_avg = weekday_avg.reindex([d for d in weekday_order if d in weekday_avg.index])
        
        for day, avg_sales in weekday_avg.items():
            print(f"{day:12s}: {avg_sales:>10,.2f}")
        
        best_day = weekday_avg.idxmax()
        worst_day = weekday_avg.idxmin()
        print(f"\n[OK] Best day: {best_day} ({weekday_avg[best_day]:,.2f} avg sales)")
        print(f"[--] Worst day: {worst_day} ({weekday_avg[worst_day]:,.2f} avg sales)")
        
        return yearly_sales, monthly_avg, weekday_avg
    
    def seasonal_analysis(self):
        print("\n" + "="*80)
        print("SEASONAL ANALYSIS")
        print("="*80)
        
        def get_season(month):
            if month in [12, 1, 2]:
                return 'Winter'
            elif month in [3, 4, 5]:
                return 'Spring'
            elif month in [6, 7, 8]:
                return 'Summer'
            else:
                return 'Fall'
        
        self.df['season'] = self.df['month'].apply(get_season)
        seasonal_sales = self.df.groupby('season')['total_sales'].agg(['sum', 'mean', 'count'])
        seasonal_sales.columns = ['Total Sales', 'Avg Daily Sales', 'Number of Days']
        seasonal_sales = seasonal_sales.sort_values('Total Sales', ascending=False)
        
        print("\n[SALES BY SEASON]")
        print("-"*80)
        print(seasonal_sales.round(2))
        
        return seasonal_sales
    
    def top_performing_days(self, n=10):
        print("\n" + "="*80)
        print(f"TOP {n} PERFORMING DAYS")
        print("="*80)
        
        top_days = self.df.nlargest(n, 'total_sales')[['datum', 'total_sales', 'weekday']]
        
        print(f"\n[TOP {n} DAYS BY TOTAL SALES]")
        print("-"*80)
        for i, row in enumerate(top_days.itertuples(), 1):
            print(f"{i:2d}. {row.datum.strftime('%Y-%m-%d')} ({row.weekday:9s}) | Sales: {row.total_sales:>10,.2f}")
        
        return top_days
    
    def correlation_analysis(self):
        print("\n" + "="*80)
        print("CORRELATION ANALYSIS")
        print("="*80)
        
        corr_matrix = self.df[self.drug_columns].corr()
        
        print("\n[CORRELATION BETWEEN DRUG CATEGORIES]")
        print("-"*80)
        print("(Values close to 1 indicate strong positive correlation)")
        print(corr_matrix.round(3))
        
        return corr_matrix
    
    def generate_summary_report(self):
        print("\n" + "="*80)
        print("EXECUTIVE SUMMARY REPORT")
        print("="*80)
        
        total_sales = self.df['total_sales'].sum()
        avg_daily = self.df['total_sales'].mean()
        num_days = len(self.df)
        
        category_totals = {self.drug_names[col]: self.df[col].sum() for col in self.drug_columns}
        top_category = max(category_totals, key=category_totals.get)
        top_category_sales = category_totals[top_category]
        top_category_share = (top_category_sales / total_sales) * 100
        
        print(f"""
[DATASET OVERVIEW]
  - Analysis Period: {self.df['datum'].min().strftime('%Y-%m-%d')} to {self.df['datum'].max().strftime('%Y-%m-%d')}
  - Total Days: {num_days:,}
  - Total Sales: {total_sales:,.2f}
  - Average Daily Sales: {avg_daily:,.2f}

[TOP PERFORMER]
  - Best Category: {top_category}
  - Total Sales: {top_category_sales:,.2f}
  - Market Share: {top_category_share:.2f}%

[GROWTH TRENDS]
  - Year-over-Year trends available in temporal analysis
  - Seasonal patterns identified
  - Weekday patterns analyzed
""")


if __name__ == "__main__":
    print("="*80)
    print("PHARMACEUTICAL SALES - EXPLORATORY DATA ANALYSIS")
    print("="*80)
    print("\nTo use this script:")
    print("1. Load your data using data_loader.py")
    print("2. Create PharmaEDA object: eda = PharmaEDA(df)")
    print("3. Run analyses")