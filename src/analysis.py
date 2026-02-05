"""
Analysis functions for COVID-19 data.

This module contains various analysis functions for COVID-19 data.
"""

import pandas as pd
import numpy as np

def get_top_countries(df, metric='total_cases', n=20):
    """
    Get top N countries by a specific metric.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
    metric : str
        Metric to rank by (e.g., 'total_cases', 'total_deaths')
    n : int
        Number of top countries to return
        
    Returns:
    --------
    pd.DataFrame : Top N countries
    """
    # Get latest data for each country
    latest = df.sort_values('date').groupby('location').tail(1)
    
    # Exclude aggregated regions
    exclude = ['World', 'Europe', 'Asia', 'North America', 'South America', 
               'Africa', 'Oceania', 'European Union', 'High income', 
               'Upper middle income', 'Lower middle income', 'Low income']
    
    latest = latest[~latest['location'].isin(exclude)]
    
    # Sort by metric and get top N
    # Build column list to avoid duplicates
    cols = ['location']
    if metric not in cols:
        cols.append(metric)
    for col in ['total_cases', 'total_deaths', 'population']:
        if col not in cols:
            cols.append(col)
    
    top = latest.nlargest(n, metric)[cols]
    
    return top.reset_index(drop=True)

def calculate_trends(df, country, days=30):
    """
    Calculate recent trends for a country.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
    country : str
        Country name
    days : int
        Number of recent days to analyze
        
    Returns:
    --------
    dict : Trend statistics
    """
    country_data = df[df['location'] == country].sort_values('date').tail(days)
    
    if len(country_data) == 0:
        return None
    
    trends = {
        'avg_new_cases': country_data['new_cases'].mean(),
        'avg_new_deaths': country_data['new_deaths'].mean(),
        'total_new_cases': country_data['new_cases'].sum(),
        'total_new_deaths': country_data['new_deaths'].sum(),
        'trend_direction': 'increasing' if country_data['new_cases'].iloc[-1] > country_data['new_cases'].iloc[0] else 'decreasing'
    }
    
    return trends

def compare_countries(df, countries, metric='total_cases'):
    """
    Compare multiple countries on a specific metric.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
    countries : list
        List of country names
    metric : str
        Metric to compare
        
    Returns:
    --------
    pd.DataFrame : Comparison data
    """
    comparison = []
    
    for country in countries:
        country_data = df[df['location'] == country].sort_values('date')
        if len(country_data) > 0:
            latest = country_data.iloc[-1]
            comparison.append({
                'country': country,
                metric: latest.get(metric, 0),
                'population': latest.get('population', 0)
            })
    
    return pd.DataFrame(comparison)

def get_time_series(df, countries=None, metric='new_cases'):
    """
    Get time series data for specified countries.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
    countries : list or None
        List of countries (None for all)
    metric : str
        Metric to extract
        
    Returns:
    --------
    pd.DataFrame : Time series data
    """
    if countries is None:
        data = df.copy()
    else:
        data = df[df['location'].isin(countries)].copy()
    
    # Pivot to have countries as columns
    time_series = data.pivot_table(
        index='date',
        columns='location',
        values=metric,
        aggfunc='first'
    )
    
    return time_series

def calculate_vaccination_progress(df):
    """
    Calculate vaccination progress for all countries.
    
    Parameters:
    -----------
    df : pd.DataFrame
        COVID-19 dataset
        
    Returns:
    --------
    pd.DataFrame : Vaccination statistics
    """
    latest = df.sort_values('date').groupby('location').tail(1)
    
    # Calculate vaccination rates
    latest['vaccination_rate'] = (latest['people_vaccinated'] / latest['population'] * 100).round(2)
    latest['full_vaccination_rate'] = (latest['people_fully_vaccinated'] / latest['population'] * 100).round(2)
    
    cols = ['location', 'people_vaccinated', 'people_fully_vaccinated', 
            'vaccination_rate', 'full_vaccination_rate', 'population']
    
    available_cols = [col for col in cols if col in latest.columns]
    
    return latest[available_cols].sort_values('vaccination_rate', ascending=False).reset_index(drop=True)
