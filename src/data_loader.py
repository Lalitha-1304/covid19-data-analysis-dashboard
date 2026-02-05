"""
COVID-19 Data Loader and Preprocessor

This module handles downloading and preprocessing COVID-19 data from Our World in Data.
"""

import pandas as pd
import numpy as np
import requests
import os
from datetime import datetime

# Our World in Data COVID-19 dataset URL
COVID_DATA_URL = "https://covid.ourworldindata.org/data/owid-covid-data.csv"

def download_covid_data(save_path='data/covid_data.csv'):
    """
    Download the latest COVID-19 data from Our World in Data.
    
    Parameters:
    -----------
    save_path : str
        Path where the downloaded data will be saved
        
    Returns:
    --------
    str : Path to the downloaded file
    """
    print("Downloading COVID-19 data from Our World in Data...")
    
    try:
        response = requests.get(COVID_DATA_URL)
        response.raise_for_status()
        
        # Create data directory if it doesn't exist
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        
        # Save the data
        with open(save_path, 'wb') as f:
            f.write(response.content)
        
        print(f"[OK] Data downloaded successfully to {save_path}")
        return save_path
    
    except Exception as e:
        print(f"[ERROR] Error downloading data: {e}")
        raise

def load_covid_data(file_path='data/covid_data.csv', download=True):
    """
    Load COVID-19 data from file or download if not exists.
    
    Parameters:
    -----------
    file_path : str
        Path to the COVID-19 data file
    download : bool
        Whether to download data if file doesn't exist
        
    Returns:
    --------
    pd.DataFrame : COVID-19 dataset
    """
    # Download if file doesn't exist
    if not os.path.exists(file_path) and download:
        download_covid_data(file_path)
    
    print(f"Loading data from {file_path}...")
    df = pd.read_csv(file_path)
    print(f"[OK] Loaded {len(df):,} rows and {len(df.columns)} columns")
    
    return df

def preprocess_data(df):
    """
    Preprocess and clean the COVID-19 data.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Raw COVID-19 dataset
        
    Returns:
    --------
    pd.DataFrame : Cleaned and preprocessed dataset
    """
    print("\nPreprocessing data...")
    
    # Create a copy to avoid modifying original
    df_clean = df.copy()
    
    # Convert date column to datetime
    df_clean['date'] = pd.to_datetime(df_clean['date'])
    
    # Sort by location and date
    df_clean = df_clean.sort_values(['location', 'date'])
    
    # Calculate derived metrics
    # Mortality rate (deaths per 100 cases)
    df_clean['mortality_rate'] = (df_clean['total_deaths'] / df_clean['total_cases'] * 100).round(2)
    
    # Case fatality rate (same as mortality rate, but commonly used term)
    df_clean['case_fatality_rate'] = df_clean['mortality_rate']
    
    # Daily growth rate for cases (percentage change)
    df_clean['cases_growth_rate'] = df_clean.groupby('location')['new_cases'].pct_change() * 100
    
    # Daily growth rate for deaths
    df_clean['deaths_growth_rate'] = df_clean.groupby('location')['new_deaths'].pct_change() * 100
    
    # 7-day rolling average for new cases
    df_clean['new_cases_smoothed_custom'] = df_clean.groupby('location')['new_cases'].transform(
        lambda x: x.rolling(window=7, min_periods=1).mean()
    )
    
    # 7-day rolling average for new deaths
    df_clean['new_deaths_smoothed_custom'] = df_clean.groupby('location')['new_deaths'].transform(
        lambda x: x.rolling(window=7, min_periods=1).mean()
    )
    
    # Replace infinite values with NaN
    df_clean = df_clean.replace([np.inf, -np.inf], np.nan)
    
    print(f"[OK] Preprocessing complete")
    print(f"  - Date range: {df_clean['date'].min()} to {df_clean['date'].max()}")
    print(f"  - Number of countries/regions: {df_clean['location'].nunique()}")
    
    return df_clean

def get_country_data(df, country):
    """
    Get data for a specific country.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
    country : str
        Country name
        
    Returns:
    --------
    pd.DataFrame : Data for the specified country
    """
    return df[df['location'] == country].copy()

def get_latest_stats(df):
    """
    Get the latest statistics for all countries.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
        
    Returns:
    --------
    pd.DataFrame : Latest statistics for each country
    """
    # Get the latest date for each country
    latest = df.sort_values('date').groupby('location').tail(1)
    
    # Select relevant columns
    cols = ['location', 'date', 'total_cases', 'total_deaths', 'total_vaccinations',
            'people_vaccinated', 'people_fully_vaccinated', 'population', 
            'mortality_rate', 'total_cases_per_million', 'total_deaths_per_million']
    
    # Only include columns that exist
    available_cols = [col for col in cols if col in latest.columns]
    
    return latest[available_cols].reset_index(drop=True)

def get_global_summary(df):
    """
    Get global summary statistics.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
        
    Returns:
    --------
    dict : Global statistics
    """
    # Filter for 'World' data if available
    world_data = df[df['location'] == 'World']
    
    if len(world_data) > 0:
        latest = world_data.sort_values('date').iloc[-1]
        
        summary = {
            'total_cases': latest.get('total_cases', 0),
            'total_deaths': latest.get('total_deaths', 0),
            'total_vaccinations': latest.get('total_vaccinations', 0),
            'mortality_rate': latest.get('mortality_rate', 0),
            'latest_date': latest['date']
        }
    else:
        # Aggregate from all countries
        latest_by_country = get_latest_stats(df)
        summary = {
            'total_cases': latest_by_country['total_cases'].sum(),
            'total_deaths': latest_by_country['total_deaths'].sum(),
            'total_vaccinations': latest_by_country.get('total_vaccinations', pd.Series([0])).sum(),
            'mortality_rate': (latest_by_country['total_deaths'].sum() / 
                             latest_by_country['total_cases'].sum() * 100),
            'latest_date': latest_by_country['date'].max()
        }
    
    return summary

if __name__ == "__main__":
    # Test the data loader
    print("=" * 60)
    print("COVID-19 Data Loader Test")
    print("=" * 60)
    
    # Download and load data
    df = load_covid_data()
    
    # Preprocess
    df_clean = preprocess_data(df)
    
    # Get global summary
    summary = get_global_summary(df_clean)
    print("\n" + "=" * 60)
    print("Global Summary")
    print("=" * 60)
    print(f"Total Cases: {summary['total_cases']:,.0f}")
    print(f"Total Deaths: {summary['total_deaths']:,.0f}")
    print(f"Mortality Rate: {summary['mortality_rate']:.2f}%")
    print(f"Latest Date: {summary['latest_date']}")
    
    # Save processed data
    output_path = 'data/covid_data_processed.csv'
    df_clean.to_csv(output_path, index=False)
    print(f"\n[OK] Processed data saved to {output_path}")
