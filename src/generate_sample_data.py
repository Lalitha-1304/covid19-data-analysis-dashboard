"""
Sample COVID-19 data generator for testing when network is unavailable.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_sample_data():
    """Generate sample COVID-19 data for testing"""
    
    # Countries to include
    countries = [
        'United States', 'India', 'Brazil', 'United Kingdom', 'France',
        'Germany', 'Italy', 'Spain', 'Canada', 'Australia',
        'Japan', 'South Korea', 'Mexico', 'Argentina', 'South Africa'
    ]
    
    iso_codes = {
        'United States': 'USA', 'India': 'IND', 'Brazil': 'BRA', 
        'United Kingdom': 'GBR', 'France': 'FRA', 'Germany': 'DEU',
        'Italy': 'ITA', 'Spain': 'ESP', 'Canada': 'CAN', 
        'Australia': 'AUS', 'Japan': 'JPN', 'South Korea': 'KOR',
        'Mexico': 'MEX', 'Argentina': 'ARG', 'South Africa': 'ZAF'
    }
    
    populations = {
        'United States': 331000000, 'India': 1380000000, 'Brazil': 212000000,
        'United Kingdom': 67000000, 'France': 65000000, 'Germany': 83000000,
        'Italy': 60000000, 'Spain': 47000000, 'Canada': 38000000,
        'Australia': 25000000, 'Japan': 126000000, 'South Korea': 52000000,
        'Mexico': 128000000, 'Argentina': 45000000, 'South Africa': 59000000
    }
    
    # Date range: 2020-01-01 to present
    start_date = datetime(2020, 1, 1)
    end_date = datetime.now()
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')
    
    data = []
    
    for country in countries:
        # Generate realistic COVID-19 progression
        days = len(date_range)
        
        # Simulate waves with different peaks
        wave1 = np.exp(-(np.arange(days) - 100)**2 / 5000) * 50000
        wave2 = np.exp(-(np.arange(days) - 300)**2 / 8000) * 80000
        wave3 = np.exp(-(np.arange(days) - 500)**2 / 10000) * 120000
        wave4 = np.exp(-(np.arange(days) - 700)**2 / 7000) * 60000
        
        # Scale by country population
        pop_factor = populations[country] / 100000000
        new_cases_base = (wave1 + wave2 + wave3 + wave4) * pop_factor
        
        # Add some randomness
        np.random.seed(hash(country) % 10000)
        new_cases = new_cases_base * (1 + np.random.normal(0, 0.2, days))
        new_cases = np.maximum(new_cases, 0)  # No negative cases
        
        # Calculate cumulative cases
        total_cases = np.cumsum(new_cases)
        
        # Deaths (roughly 1-3% of cases with delay)
        mortality_rate = np.random.uniform(0.01, 0.03)
        new_deaths = new_cases * mortality_rate * np.random.uniform(0.8, 1.2, days)
        new_deaths = np.maximum(new_deaths, 0)
        total_deaths = np.cumsum(new_deaths)
        
        # Vaccinations (starting around day 300)
        vaccinations = np.zeros(days)
        vax_start = 300
        if days > vax_start:
            vax_rate = populations[country] * 0.002  # 0.2% per day
            vaccinations[vax_start:] = np.cumsum(np.ones(days - vax_start) * vax_rate)
            vaccinations = np.minimum(vaccinations, populations[country] * 0.8)  # Max 80% vaccinated
        
        # 7-day smoothed values
        new_cases_smoothed = pd.Series(new_cases).rolling(window=7, min_periods=1).mean().values
        new_deaths_smoothed = pd.Series(new_deaths).rolling(window=7, min_periods=1).mean().values
        
        # Create records for each date
        for i, date in enumerate(date_range):
            record = {
                'location': country,
                'iso_code': iso_codes[country],
                'date': date,
                'total_cases': total_cases[i],
                'new_cases': new_cases[i],
                'new_cases_smoothed': new_cases_smoothed[i],
                'total_deaths': total_deaths[i],
                'new_deaths': new_deaths[i],
                'new_deaths_smoothed': new_deaths_smoothed[i],
                'total_cases_per_million': (total_cases[i] / populations[country]) * 1000000,
                'total_deaths_per_million': (total_deaths[i] / populations[country]) * 1000000,
                'population': populations[country],
                'total_vaccinations': vaccinations[i] if i >= vax_start else 0,
                'people_vaccinated': vaccinations[i] * 0.9 if i >= vax_start else 0,
                'people_fully_vaccinated': vaccinations[i] * 0.7 if i >= vax_start else 0,
            }
            data.append(record)
    
    # Add World aggregate
    df_countries = pd.DataFrame(data)
    world_data = []
    
    for date in date_range:
        date_data = df_countries[df_countries['date'] == date]
        world_record = {
            'location': 'World',
            'iso_code': 'OWID_WRL',
            'date': date,
            'total_cases': date_data['total_cases'].sum(),
            'new_cases': date_data['new_cases'].sum(),
            'new_cases_smoothed': date_data['new_cases_smoothed'].sum(),
            'total_deaths': date_data['total_deaths'].sum(),
            'new_deaths': date_data['new_deaths'].sum(),
            'new_deaths_smoothed': date_data['new_deaths_smoothed'].sum(),
            'total_cases_per_million': 0,  # Not applicable for world
            'total_deaths_per_million': 0,
            'population': date_data['population'].sum(),
            'total_vaccinations': date_data['total_vaccinations'].sum(),
            'people_vaccinated': date_data['people_vaccinated'].sum(),
            'people_fully_vaccinated': date_data['people_fully_vaccinated'].sum(),
        }
        world_data.append(world_record)
    
    # Combine all data
    df = pd.concat([df_countries, pd.DataFrame(world_data)], ignore_index=True)
    
    return df

if __name__ == "__main__":
    print("Generating sample COVID-19 data...")
    df = generate_sample_data()
    
    # Save to CSV
    output_path = 'data/covid_data.csv'
    df.to_csv(output_path, index=False)
    
    print(f"[OK] Sample data generated and saved to {output_path}")
    print(f"  Total records: {len(df):,}")
    print(f"  Countries: {df['location'].nunique()}")
    print(f"  Date range: {df['date'].min()} to {df['date'].max()}")
