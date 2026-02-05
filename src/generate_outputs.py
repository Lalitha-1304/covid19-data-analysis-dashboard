"""
Script to generate all project visualizations for the README.
"""

import sys
import os
import matplotlib.pyplot as plt

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.data_loader import load_covid_data, preprocess_data
from src.visualizations import (plot_global_trends, plot_top_countries, 
                                plot_country_comparison, plot_mortality_rate)

def main():
    print("Generating visualizations for project output...")
    
    # Load data
    df = load_covid_data()
    df = preprocess_data(df)
    
    # Ensure outputs directory exists
    os.makedirs('outputs', exist_ok=True)
    
    # Generate all plots
    print("1. Plotting global trends...")
    plot_global_trends(df, save_path='outputs/global_trends.png')
    
    print("2. Plotting top countries by cases...")
    plot_top_countries(df, metric='total_cases', n=10, save_path='outputs/top_countries_cases.png')
    
    print("3. Plotting mortality rates...")
    plot_mortality_rate(df, n=15, save_path='outputs/mortality_rates.png')
    
    print("4. Plotting country comparison...")
    countries = ['United States', 'India', 'Brazil', 'United Kingdom', 'France']
    plot_country_comparison(df, countries, metric='new_cases_smoothed', 
                           save_path='outputs/country_comparison.png')
    
    print("\n[OK] All visualizations generated successfully in the 'outputs/' folder!")

if __name__ == "__main__":
    main()
