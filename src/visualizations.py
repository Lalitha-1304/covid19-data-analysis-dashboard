"""
Visualization functions for COVID-19 data.

This module contains functions to create various visualizations.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import os

# Set style for matplotlib
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

def plot_global_trends(df, save_path='outputs/global_trends.png'):
    """
    Plot global COVID-19 trends over time.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
    save_path : str
        Path to save the plot
    """
    # Filter for World data
    world = df[df['location'] == 'World'].sort_values('date')
    
    if len(world) == 0:
        print("No global data available")
        return
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    fig.suptitle('Global COVID-19 Trends', fontsize=16, fontweight='bold')
    
    # Total cases
    axes[0, 0].plot(world['date'], world['total_cases'], linewidth=2, color='#1f77b4')
    axes[0, 0].set_title('Total Cases Over Time', fontweight='bold')
    axes[0, 0].set_xlabel('Date')
    axes[0, 0].set_ylabel('Total Cases')
    axes[0, 0].ticklabel_format(style='plain', axis='y')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Total deaths
    axes[0, 1].plot(world['date'], world['total_deaths'], linewidth=2, color='#d62728')
    axes[0, 1].set_title('Total Deaths Over Time', fontweight='bold')
    axes[0, 1].set_xlabel('Date')
    axes[0, 1].set_ylabel('Total Deaths')
    axes[0, 1].ticklabel_format(style='plain', axis='y')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Daily new cases (smoothed)
    axes[1, 0].plot(world['date'], world['new_cases_smoothed'], linewidth=2, color='#ff7f0e')
    axes[1, 0].set_title('Daily New Cases (7-day Average)', fontweight='bold')
    axes[1, 0].set_xlabel('Date')
    axes[1, 0].set_ylabel('New Cases')
    axes[1, 0].ticklabel_format(style='plain', axis='y')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Daily new deaths (smoothed)
    axes[1, 1].plot(world['date'], world['new_deaths_smoothed'], linewidth=2, color='#9467bd')
    axes[1, 1].set_title('Daily New Deaths (7-day Average)', fontweight='bold')
    axes[1, 1].set_xlabel('Date')
    axes[1, 1].set_ylabel('New Deaths')
    axes[1, 1].ticklabel_format(style='plain', axis='y')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"[OK] Saved global trends plot to {save_path}")
    plt.close()

def plot_top_countries(df, metric='total_cases', n=20, save_path='outputs/top_countries.png'):
    """
    Plot top countries by a specific metric.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
    metric : str
        Metric to rank by
    n : int
        Number of countries to show
    save_path : str
        Path to save the plot
    """
    # Get latest data
    latest = df.sort_values('date').groupby('location').tail(1)
    
    # Exclude aggregated regions
    exclude = ['World', 'Europe', 'Asia', 'North America', 'South America', 
               'Africa', 'Oceania', 'European Union', 'High income', 
               'Upper middle income', 'Lower middle income', 'Low income']
    
    latest = latest[~latest['location'].isin(exclude)]
    
    # Get top N
    top = latest.nlargest(n, metric)
    
    # Create plot
    fig, ax = plt.subplots(figsize=(12, 8))
    
    bars = ax.barh(range(len(top)), top[metric], color=sns.color_palette("viridis", len(top)))
    ax.set_yticks(range(len(top)))
    ax.set_yticklabels(top['location'])
    ax.set_xlabel(metric.replace('_', ' ').title(), fontweight='bold')
    ax.set_title(f'Top {n} Countries by {metric.replace("_", " ").title()}', 
                 fontsize=14, fontweight='bold')
    ax.invert_yaxis()
    ax.ticklabel_format(style='plain', axis='x')
    ax.grid(True, alpha=0.3, axis='x')
    
    # Add value labels
    for i, (idx, row) in enumerate(top.iterrows()):
        ax.text(row[metric], i, f' {row[metric]:,.0f}', 
                va='center', fontsize=9)
    
    plt.tight_layout()
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"[OK] Saved top countries plot to {save_path}")
    plt.close()

def plot_country_comparison(df, countries, metric='new_cases_smoothed', 
                           save_path='outputs/country_comparison.png'):
    """
    Compare multiple countries on a time series metric.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
    countries : list
        List of country names
    metric : str
        Metric to compare
    save_path : str
        Path to save the plot
    """
    fig, ax = plt.subplots(figsize=(14, 8))
    
    for country in countries:
        country_data = df[df['location'] == country].sort_values('date')
        if len(country_data) > 0:
            ax.plot(country_data['date'], country_data[metric], 
                   linewidth=2, label=country, alpha=0.8)
    
    ax.set_xlabel('Date', fontweight='bold')
    ax.set_ylabel(metric.replace('_', ' ').title(), fontweight='bold')
    ax.set_title(f'{metric.replace("_", " ").title()} - Country Comparison', 
                 fontsize=14, fontweight='bold')
    ax.legend(loc='best', framealpha=0.9)
    ax.grid(True, alpha=0.3)
    ax.ticklabel_format(style='plain', axis='y')
    
    plt.tight_layout()
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"[OK] Saved country comparison plot to {save_path}")
    plt.close()

def plot_mortality_rate(df, n=20, save_path='outputs/mortality_rates.png'):
    """
    Plot mortality rates for top countries.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
    n : int
        Number of countries to show
    save_path : str
        Path to save the plot
    """
    # Get latest data
    latest = df.sort_values('date').groupby('location').tail(1)
    
    # Exclude aggregated regions and countries with very few cases
    exclude = ['World', 'Europe', 'Asia', 'North America', 'South America', 
               'Africa', 'Oceania', 'European Union', 'High income', 
               'Upper middle income', 'Lower middle income', 'Low income']
    
    latest = latest[~latest['location'].isin(exclude)]
    latest = latest[latest['total_cases'] >= 10000]  # At least 10k cases for meaningful rate
    
    # Get top by total cases, then show their mortality rates
    top = latest.nlargest(n, 'total_cases')
    top = top.sort_values('mortality_rate', ascending=True)
    
    # Create plot
    fig, ax = plt.subplots(figsize=(12, 8))
    
    bars = ax.barh(range(len(top)), top['mortality_rate'], 
                   color=sns.color_palette("RdYlGn_r", len(top)))
    ax.set_yticks(range(len(top)))
    ax.set_yticklabels(top['location'])
    ax.set_xlabel('Mortality Rate (%)', fontweight='bold')
    ax.set_title(f'Mortality Rates - Top {n} Countries by Total Cases', 
                 fontsize=14, fontweight='bold')
    ax.invert_yaxis()
    ax.grid(True, alpha=0.3, axis='x')
    
    # Add value labels
    for i, (idx, row) in enumerate(top.iterrows()):
        ax.text(row['mortality_rate'], i, f' {row["mortality_rate"]:.2f}%', 
                va='center', fontsize=9)
    
    plt.tight_layout()
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"[OK] Saved mortality rates plot to {save_path}")
    plt.close()

def create_interactive_world_map(df, metric='total_cases_per_million', 
                                 save_path='outputs/world_map.html'):
    """
    Create an interactive world map visualization.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
    metric : str
        Metric to visualize
    save_path : str
        Path to save the HTML file
    """
    # Get latest data
    latest = df.sort_values('date').groupby('location').tail(1)
    
    # Create choropleth map
    fig = px.choropleth(latest,
                        locations='iso_code',
                        color=metric,
                        hover_name='location',
                        hover_data=['total_cases', 'total_deaths', 'population'],
                        color_continuous_scale='Reds',
                        title=f'COVID-19: {metric.replace("_", " ").title()} by Country')
    
    fig.update_layout(
        geo=dict(showframe=False, showcoastlines=True, projection_type='equirectangular'),
        height=600
    )
    
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    fig.write_html(save_path)
    print(f"[OK] Saved interactive world map to {save_path}")
