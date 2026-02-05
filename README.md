# COVID-19 Data Analysis Project

A comprehensive data analysis project to analyze COVID-19 spread, recovery, and mortality trends across countries and regions using Python, with interactive visualizations and a dashboard.

## 📊 Project Overview

This project provides:
- **Data Analysis**: Comprehensive exploratory data analysis of COVID-19 trends
- **Visualizations**: Multiple charts and graphs showing key patterns and insights
- **Interactive Dashboard**: Streamlit-based dashboard for real-time data exploration
- **Statistical Insights**: Mortality rates, case trends, and country comparisons

## 📁 Project Structure

```
Covid-19/
├── data/                          # Raw and processed COVID-19 data
├── notebooks/                     # Jupyter notebooks for analysis
│   ├── 01_exploratory_analysis.ipynb
│   └── 02_visualizations.ipynb
├── src/                          # Python source code
│   ├── data_loader.py           # Data loading and preprocessing
│   ├── analysis.py              # Analysis functions
│   └── visualizations.py        # Visualization functions
├── dashboard/                    # Interactive Streamlit dashboard
│   └── app.py
├── outputs/                      # Generated visualizations
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd c:\Users\padav\Desktop\Covid-19
   ```

2. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Download the data** (automatic on first run):
   ```bash
   python src/data_loader.py
   ```

## 📈 Usage

### 1. Run Jupyter Notebooks

**Exploratory Analysis**:
```bash
jupyter notebook notebooks/01_exploratory_analysis.ipynb
```

This notebook includes:
- Data loading and preprocessing
- Global COVID-19 statistics
- Country-level analysis
- Mortality rate analysis
- Time series trends

**Generate Visualizations**:
```bash
jupyter notebook notebooks/02_visualizations.ipynb
```

This notebook creates and saves:
- Global trend charts
- Top countries comparisons
- Mortality rate visualizations
- Interactive world maps

### 2. Launch Interactive Dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your browser with:
- **Global Overview**: Key metrics and statistics
- **Interactive Filters**: Select countries, date ranges, and metrics
- **Time Series Charts**: Compare trends across countries
- **World Map**: Geographic visualization of COVID-19 impact
- **Top Countries**: Rankings by various metrics

### 3. Use Python Scripts Directly

```python
from src.data_loader import load_covid_data, preprocess_data
from src.analysis import get_top_countries

# Load data
df = load_covid_data()
df = preprocess_data(df)

# Get top 10 countries by cases
top_countries = get_top_countries(df, metric='total_cases', n=10)
print(top_countries)
```

## 📊 Data Source

This project uses COVID-19 data from [Our World in Data](https://ourworldindata.org/coronavirus), which aggregates data from:
- Johns Hopkins University
- World Health Organization (WHO)
- Government health departments
- Other official sources

The dataset is updated regularly and includes:
- Confirmed cases and deaths
- Testing data
- Vaccination statistics
- Demographic information
- Geographic data

## 🔍 Key Features

### Analysis Capabilities
- ✅ Global and country-level trend analysis
- ✅ Mortality rate calculations
- ✅ Time series analysis with 7-day rolling averages
- ✅ Country comparisons and rankings
- ✅ Statistical summaries and distributions

### Visualizations
- ✅ Line charts for temporal trends
- ✅ Bar charts for country comparisons
- ✅ Heatmaps for correlation analysis
- ✅ Interactive Plotly charts
- ✅ Geographic choropleth maps

### Dashboard Features
- ✅ Real-time data filtering
- ✅ Multi-country comparison
- ✅ Date range selection
- ✅ Multiple metric views
- ✅ Responsive design

## 📝 Example Insights

The analysis reveals:
- **Global Impact**: Total cases, deaths, and mortality rates worldwide
- **Regional Patterns**: Variation in COVID-19 impact across countries
- **Temporal Trends**: How the pandemic evolved over time
- **Mortality Analysis**: Case fatality rates and their distribution
- **Vaccination Progress**: Coverage rates across countries (where available)

## 🛠️ Technologies Used

- **Python 3.x**: Core programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **Matplotlib & Seaborn**: Static visualizations
- **Plotly**: Interactive charts
- **Streamlit**: Dashboard framework
- **Jupyter**: Interactive notebooks

## 📦 Dependencies

See `requirements.txt` for the complete list of dependencies:
- pandas
- numpy
- matplotlib
- seaborn
- plotly
- streamlit
- jupyter
- requests

## 🤝 Contributing

This is an educational/analytical project. Feel free to:
- Extend the analysis with additional metrics
- Add new visualizations
- Improve the dashboard UI
- Optimize data processing

## 📄 License

This project is for educational and analytical purposes. The COVID-19 data is provided by Our World in Data under Creative Commons BY license.

## 🙏 Acknowledgments

- **Our World in Data** for providing comprehensive COVID-19 data
- **Johns Hopkins University** for their COVID-19 tracking efforts
- **WHO** and other health organizations for data collection

## 📞 Support

For questions or issues:
1. Check the Jupyter notebooks for detailed examples
2. Review the code documentation in each module
3. Refer to the data source documentation

---

**Last Updated**: February 2026

**Data Source**: [Our World in Data - Coronavirus Pandemic](https://ourworldindata.org/coronavirus)
