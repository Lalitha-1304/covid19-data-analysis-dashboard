"""
COVID-19 Interactive Dashboard

A Streamlit dashboard for exploring COVID-19 data with interactive filters and visualizations.

To run: streamlit run dashboard/app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.data_loader import load_covid_data, preprocess_data, get_global_summary
from src.analysis import get_top_countries

# Page configuration
st.set_page_config(
    page_title="COVID-19 Dashboard",
    page_icon="🦠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

# Cache data loading
@st.cache_data
def load_data():
    """Load and cache COVID-19 data"""
    df_raw = load_covid_data()
    df = preprocess_data(df_raw)
    return df

# Load data
with st.spinner('Loading COVID-19 data...'):
    df = load_data()

# Header
st.markdown('<h1 class="main-header">🦠 COVID-19 Global Dashboard</h1>', unsafe_allow_html=True)
st.markdown('---')

# Sidebar filters
st.sidebar.header('📊 Filters')

# Get list of countries (exclude aggregated regions)
exclude = ['World', 'Europe', 'Asia', 'North America', 'South America', 
           'Africa', 'Oceania', 'European Union', 'High income', 
           'Upper middle income', 'Lower middle income', 'Low income']

countries = sorted([c for c in df['location'].unique() if c not in exclude])

# Country selection
selected_countries = st.sidebar.multiselect(
    'Select Countries',
    options=countries,
    default=['United States', 'India', 'Brazil', 'United Kingdom', 'France'][:min(5, len(countries))]
)

# Date range
min_date = df['date'].min().date()
max_date = df['date'].max().date()

date_range = st.sidebar.date_input(
    'Date Range',
    value=(max_date - timedelta(days=365), max_date),
    min_value=min_date,
    max_value=max_date
)

# Metric selection
metric_options = {
    'New Cases (7-day avg)': 'new_cases_smoothed',
    'New Deaths (7-day avg)': 'new_deaths_smoothed',
    'Total Cases': 'total_cases',
    'Total Deaths': 'total_deaths',
    'Cases per Million': 'total_cases_per_million',
    'Deaths per Million': 'total_deaths_per_million'
}

selected_metric_name = st.sidebar.selectbox(
    'Select Metric',
    options=list(metric_options.keys())
)
selected_metric = metric_options[selected_metric_name]

# Global Summary
st.header('🌍 Global Overview')

global_summary = get_global_summary(df)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Cases",
        value=f"{global_summary['total_cases']:,.0f}",
        delta=None
    )

with col2:
    st.metric(
        label="Total Deaths",
        value=f"{global_summary['total_deaths']:,.0f}",
        delta=None
    )

with col3:
    st.metric(
        label="Mortality Rate",
        value=f"{global_summary['mortality_rate']:.2f}%",
        delta=None
    )

with col4:
    st.metric(
        label="Latest Update",
        value=global_summary['latest_date'].strftime('%Y-%m-%d'),
        delta=None
    )

st.markdown('---')

# Global Trends
st.header('📈 Global Trends')

world_data = df[df['location'] == 'World'].copy()
world_data = world_data[(world_data['date'].dt.date >= date_range[0]) & 
                        (world_data['date'].dt.date <= date_range[1])]

if len(world_data) > 0:
    # Create tabs for different views
    tab1, tab2 = st.tabs(['Cumulative', 'Daily'])
    
    with tab1:
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=world_data['date'],
            y=world_data['total_cases'],
            name='Total Cases',
            line=dict(color='#1f77b4', width=2)
        ))
        fig.add_trace(go.Scatter(
            x=world_data['date'],
            y=world_data['total_deaths'],
            name='Total Deaths',
            line=dict(color='#d62728', width=2),
            yaxis='y2'
        ))
        
        fig.update_layout(
            title='Global Cumulative Cases and Deaths',
            xaxis_title='Date',
            yaxis_title='Total Cases',
            yaxis2=dict(title='Total Deaths', overlaying='y', side='right'),
            hovermode='x unified',
            height=500
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=world_data['date'],
            y=world_data['new_cases_smoothed'],
            name='New Cases (7-day avg)',
            line=dict(color='#ff7f0e', width=2),
            fill='tozeroy'
        ))
        fig.add_trace(go.Scatter(
            x=world_data['date'],
            y=world_data['new_deaths_smoothed'],
            name='New Deaths (7-day avg)',
            line=dict(color='#9467bd', width=2),
            fill='tozeroy',
            yaxis='y2'
        ))
        
        fig.update_layout(
            title='Global Daily New Cases and Deaths (7-day Average)',
            xaxis_title='Date',
            yaxis_title='New Cases',
            yaxis2=dict(title='New Deaths', overlaying='y', side='right'),
            hovermode='x unified',
            height=500
        )
        st.plotly_chart(fig, use_container_width=True)

st.markdown('---')

# Country Comparison
if selected_countries:
    st.header(f'🌐 Country Comparison - {selected_metric_name}')
    
    # Filter data for selected countries and date range
    country_data = df[df['location'].isin(selected_countries)].copy()
    country_data = country_data[(country_data['date'].dt.date >= date_range[0]) & 
                                (country_data['date'].dt.date <= date_range[1])]
    
    # Time series comparison
    fig = px.line(
        country_data,
        x='date',
        y=selected_metric,
        color='location',
        title=f'{selected_metric_name} Over Time',
        labels={'date': 'Date', selected_metric: selected_metric_name, 'location': 'Country'}
    )
    fig.update_layout(hovermode='x unified', height=500)
    st.plotly_chart(fig, use_container_width=True)
    
    # Latest statistics table
    st.subheader('📊 Latest Statistics')
    latest_country_data = country_data.sort_values('date').groupby('location').tail(1)
    
    display_cols = ['location', 'total_cases', 'total_deaths', 'mortality_rate']
    if 'people_vaccinated' in latest_country_data.columns:
        display_cols.append('people_vaccinated')
    
    available_cols = [col for col in display_cols if col in latest_country_data.columns]
    
    stats_table = latest_country_data[available_cols].sort_values('total_cases', ascending=False)
    stats_table.columns = [col.replace('_', ' ').title() for col in stats_table.columns]
    
    st.dataframe(stats_table, use_container_width=True, hide_index=True)

st.markdown('---')

# Top Countries
st.header('🏆 Top Countries')

col1, col2 = st.columns(2)

with col1:
    st.subheader('By Total Cases')
    top_cases = get_top_countries(df, metric='total_cases', n=15)
    
    fig = px.bar(
        top_cases,
        x='total_cases',
        y='location',
        orientation='h',
        title='Top 15 Countries by Total Cases',
        labels={'total_cases': 'Total Cases', 'location': 'Country'},
        color='total_cases',
        color_continuous_scale='Blues'
    )
    fig.update_layout(yaxis={'categoryorder': 'total ascending'}, height=500)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader('By Total Deaths')
    top_deaths = get_top_countries(df, metric='total_deaths', n=15)
    
    fig = px.bar(
        top_deaths,
        x='total_deaths',
        y='location',
        orientation='h',
        title='Top 15 Countries by Total Deaths',
        labels={'total_deaths': 'Total Deaths', 'location': 'Country'},
        color='total_deaths',
        color_continuous_scale='Reds'
    )
    fig.update_layout(yaxis={'categoryorder': 'total ascending'}, height=500)
    st.plotly_chart(fig, use_container_width=True)

st.markdown('---')

# World Map
st.header('🗺️ Global Map')

latest_data = df.sort_values('date').groupby('location').tail(1)

map_metric = st.selectbox(
    'Select metric for map',
    options=['total_cases_per_million', 'total_deaths_per_million', 'total_cases', 'total_deaths'],
    format_func=lambda x: x.replace('_', ' ').title()
)

fig = px.choropleth(
    latest_data,
    locations='iso_code',
    color=map_metric,
    hover_name='location',
    hover_data=['total_cases', 'total_deaths', 'population'],
    color_continuous_scale='Reds',
    title=f'{map_metric.replace("_", " ").title()} by Country'
)

fig.update_layout(
    geo=dict(showframe=False, showcoastlines=True, projection_type='natural earth'),
    height=600
)

st.plotly_chart(fig, use_container_width=True)

# Footer
st.markdown('---')
st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>Data Source: <a href='https://ourworldindata.org/coronavirus' target='_blank'>Our World in Data</a></p>
        <p>Last Updated: {}</p>
    </div>
""".format(df['date'].max().strftime('%Y-%m-%d')), unsafe_allow_html=True)
