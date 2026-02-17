"""
Data Visualization for Pharmaceutical Sales Analytics
======================================================
This script creates professional visualizations for sales analysis.

Author: Your Name
Date: February 2026
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Set style
sns.set_style('whitegrid')
sns.set_palette('husl')

class PharmaVisualizer:
    """Create visualizations for pharmaceutical sales data"""
    
    def __init__(self, df, output_dir=None):
        self.df = df.copy()
        # KATTA HARFLAR!
        self.drug_columns = ['M01AB', 'M01AE', 'N02BA', 'N02BE', 'N05B', 'N05C', 'R03', 'R06']
        
        self.drug_names = {
            'M01AB': 'Anti-inflammatory\n(Acetic acid)',
            'M01AE': 'Anti-inflammatory\n(Propionic acid)',
            'N02BA': 'Analgesics\n(Salicylic acid)',
            'N02BE': 'Paracetamol',
            'N05B': 'Anxiolytics',
            'N05C': 'Hypnotics',
            'R03': 'Respiratory',
            'R06': 'Antihistamines'
        }
        
        if output_dir is None:
            self.output_dir = Path.cwd() / 'visualizations'
        else:
            self.output_dir = Path(output_dir)
        
        self.output_dir.mkdir(exist_ok=True, parents=True)
        
        if 'datum' in self.df.columns:
            self.df['datum'] = pd.to_datetime(self.df['datum'])
        
        if 'total_sales' not in self.df.columns:
            self.df['total_sales'] = self.df[self.drug_columns].sum(axis=1)
        
        self.df['year'] = self.df['datum'].dt.year
        self.df['month'] = self.df['datum'].dt.month
        self.df['month_name'] = self.df['datum'].dt.strftime('%B')
        self.df['weekday'] = self.df['datum'].dt.day_name()
        
        print(f"[OK] Visualizer initialized. Output directory: {self.output_dir}")
    
    def plot_sales_trend(self, save=True, show=True):
        """Plot overall sales trend over time"""
        fig, ax = plt.subplots(figsize=(14, 6))
        
        ax.plot(self.df['datum'], self.df['total_sales'], 
               linewidth=0.5, alpha=0.7, label='Daily Sales')
        
        ma_30 = self.df['total_sales'].rolling(window=30).mean()
        ax.plot(self.df['datum'], ma_30, 
               linewidth=2, color='red', label='30-Day Moving Average')
        
        ax.set_xlabel('Date', fontsize=12, fontweight='bold')
        ax.set_ylabel('Total Sales', fontsize=12, fontweight='bold')
        ax.set_title('Pharmaceutical Sales Trend Over Time', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.legend(loc='best')
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save:
            filepath = self.output_dir / '01_sales_trend.png'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"[OK] Saved: {filepath}")
        
        if show:
            plt.show()
        else:
            plt.close()
    
    def plot_category_comparison(self, save=True, show=True):
        """Compare sales across drug categories"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        category_sales = {self.drug_names[col]: self.df[col].sum() 
                         for col in self.drug_columns}
        
        categories = list(category_sales.keys())
        sales = list(category_sales.values())
        
        sorted_data = sorted(zip(categories, sales), key=lambda x: x[1], reverse=True)
        categories, sales = zip(*sorted_data)
        
        colors = sns.color_palette('husl', len(categories))
        bars = ax1.barh(categories, sales, color=colors)
        ax1.set_xlabel('Total Sales', fontsize=12, fontweight='bold')
        ax1.set_title('Sales by Drug Category', fontsize=14, fontweight='bold', pad=20)
        ax1.grid(axis='x', alpha=0.3)
        
        for i, (bar, value) in enumerate(zip(bars, sales)):
            ax1.text(value, i, f' {value:,.0f}', 
                    va='center', fontweight='bold')
        
        ax2.pie(sales, labels=categories, autopct='%1.1f%%', 
               colors=colors, startangle=90)
        ax2.set_title('Market Share by Category', fontsize=14, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        if save:
            filepath = self.output_dir / '02_category_comparison.png'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"[OK] Saved: {filepath}")
        
        if show:
            plt.show()
        else:
            plt.close()
    
    def plot_monthly_seasonality(self, save=True, show=True):
        """Plot monthly sales patterns (seasonality)"""
        fig, ax = plt.subplots(figsize=(14, 6))
        
        monthly_data = self.df.groupby('month_name')['total_sales'].agg(['mean', 'std'])
        
        month_order = ['January', 'February', 'March', 'April', 'May', 'June',
                      'July', 'August', 'September', 'October', 'November', 'December']
        monthly_data = monthly_data.reindex([m for m in month_order if m in monthly_data.index])
        
        x = range(len(monthly_data))
        
        bars = ax.bar(x, monthly_data['mean'], 
                     yerr=monthly_data['std'],
                     capsize=5, alpha=0.8,
                     color=sns.color_palette('coolwarm', len(monthly_data)))
        
        ax.set_xlabel('Month', fontsize=12, fontweight='bold')
        ax.set_ylabel('Average Daily Sales', fontsize=12, fontweight='bold')
        ax.set_title('Monthly Sales Pattern (Seasonality)', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.set_xticks(x)
        ax.set_xticklabels(monthly_data.index, rotation=45, ha='right')
        ax.grid(axis='y', alpha=0.3)
        
        for i, (bar, value) in enumerate(zip(bars, monthly_data['mean'])):
            ax.text(i, value, f'{value:.0f}', 
                   ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        
        if save:
            filepath = self.output_dir / '03_monthly_seasonality.png'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"[OK] Saved: {filepath}")
        
        if show:
            plt.show()
        else:
            plt.close()
    
    def plot_weekday_pattern(self, save=True, show=True):
        """Plot sales pattern by day of week"""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        weekday_data = self.df.groupby('weekday')['total_sales'].mean()
        
        weekday_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 
                        'Friday', 'Saturday', 'Sunday']
        weekday_data = weekday_data.reindex([d for d in weekday_order if d in weekday_data.index])
        
        colors = ['#FF6B6B' if day in ['Saturday', 'Sunday'] else '#4ECDC4' 
                 for day in weekday_data.index]
        
        bars = ax.bar(range(len(weekday_data)), weekday_data.values, 
                     color=colors, alpha=0.8)
        
        ax.set_xlabel('Day of Week', fontsize=12, fontweight='bold')
        ax.set_ylabel('Average Sales', fontsize=12, fontweight='bold')
        ax.set_title('Sales Pattern by Day of Week', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.set_xticks(range(len(weekday_data)))
        ax.set_xticklabels(weekday_data.index, rotation=45, ha='right')
        ax.grid(axis='y', alpha=0.3)
        
        for i, (bar, value) in enumerate(zip(bars, weekday_data.values)):
            ax.text(i, value, f'{value:.0f}', 
                   ha='center', va='bottom', fontweight='bold')
        
        from matplotlib.patches import Patch
        legend_elements = [Patch(facecolor='#4ECDC4', label='Weekday'),
                          Patch(facecolor='#FF6B6B', label='Weekend')]
        ax.legend(handles=legend_elements, loc='best')
        
        plt.tight_layout()
        
        if save:
            filepath = self.output_dir / '04_weekday_pattern.png'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"[OK] Saved: {filepath}")
        
        if show:
            plt.show()
        else:
            plt.close()
    
    def plot_yearly_comparison(self, save=True, show=True):
        """Compare sales across years"""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        yearly_sales = self.df.groupby('year')['total_sales'].sum()
        
        colors = sns.color_palette('viridis', len(yearly_sales))
        bars = ax.bar(yearly_sales.index, yearly_sales.values, 
                     color=colors, alpha=0.8, width=0.6)
        
        ax.set_xlabel('Year', fontsize=12, fontweight='bold')
        ax.set_ylabel('Total Sales', fontsize=12, fontweight='bold')
        ax.set_title('Yearly Sales Comparison', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.grid(axis='y', alpha=0.3)
        
        for i in range(len(yearly_sales)):
            value = yearly_sales.values[i]
            ax.text(yearly_sales.index[i], value, f'{value:,.0f}', 
                   ha='center', va='bottom', fontweight='bold')
            
            if i > 0:
                prev_value = yearly_sales.values[i-1]
                growth = ((value - prev_value) / prev_value) * 100
                color = 'green' if growth > 0 else 'red'
                ax.text(yearly_sales.index[i], value * 0.5, 
                       f'{growth:+.1f}%', 
                       ha='center', va='center', 
                       color=color, fontweight='bold', fontsize=10)
        
        plt.tight_layout()
        
        if save:
            filepath = self.output_dir / '05_yearly_comparison.png'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"[OK] Saved: {filepath}")
        
        if show:
            plt.show()
        else:
            plt.close()
    
    def plot_correlation_heatmap(self, save=True, show=True):
        """Plot correlation heatmap between drug categories"""
        fig, ax = plt.subplots(figsize=(10, 8))
        
        corr_matrix = self.df[self.drug_columns].corr()
        
        display_names = [self.drug_names[col].replace('\n', ' ') for col in self.drug_columns]
        corr_matrix.index = display_names
        corr_matrix.columns = display_names
        
        sns.heatmap(corr_matrix, annot=True, fmt='.2f', 
                   cmap='coolwarm', center=0,
                   square=True, linewidths=1,
                   cbar_kws={'label': 'Correlation'},
                   ax=ax)
        
        ax.set_title('Correlation Between Drug Categories', 
                    fontsize=14, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        if save:
            filepath = self.output_dir / '06_correlation_heatmap.png'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"[OK] Saved: {filepath}")
        
        if show:
            plt.show()
        else:
            plt.close()
    
    def plot_distribution_boxplot(self, save=True, show=True):
        """Plot distribution of sales across categories using boxplot"""
        fig, ax = plt.subplots(figsize=(14, 6))
        
        data_to_plot = []
        labels = []
        
        for col in self.drug_columns:
            data_to_plot.append(self.df[col].values)
            labels.append(self.drug_names[col].replace('\n', ' '))
        
        bp = ax.boxplot(data_to_plot, labels=labels, patch_artist=True,
                       showmeans=True, meanline=True)
        
        colors = sns.color_palette('Set2', len(data_to_plot))
        for patch, color in zip(bp['boxes'], colors):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
        
        ax.set_xlabel('Drug Category', fontsize=12, fontweight='bold')
        ax.set_ylabel('Daily Sales', fontsize=12, fontweight='bold')
        ax.set_title('Sales Distribution by Category (Boxplot)', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.set_xticklabels(labels, rotation=45, ha='right')
        ax.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        
        if save:
            filepath = self.output_dir / '07_distribution_boxplot.png'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"[OK] Saved: {filepath}")
        
        if show:
            plt.show()
        else:
            plt.close()
    
    def create_all_visualizations(self, show=False):
        """Create all visualizations at once"""
        print("\n" + "="*80)
        print("CREATING ALL VISUALIZATIONS")
        print("="*80 + "\n")
        
        self.plot_sales_trend(save=True, show=show)
        self.plot_category_comparison(save=True, show=show)
        self.plot_monthly_seasonality(save=True, show=show)
        self.plot_weekday_pattern(save=True, show=show)
        self.plot_yearly_comparison(save=True, show=show)
        self.plot_correlation_heatmap(save=True, show=show)
        self.plot_distribution_boxplot(save=True, show=show)
        
        print("\n" + "="*80)
        print(f"[SUCCESS] ALL VISUALIZATIONS SAVED TO: {self.output_dir}")
        print("="*80)


if __name__ == "__main__":
    print("="*80)
    print("PHARMACEUTICAL SALES - DATA VISUALIZATION")
    print("="*80)
    print("\nTo use this script:")
    print("1. Load your data using data_loader.py")
    print("2. Create visualizer: viz = PharmaVisualizer(df, output_dir='path/to/save')")
    print("3. Create all visualizations: viz.create_all_visualizations()")