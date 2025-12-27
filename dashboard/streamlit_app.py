import streamlit as st
import pandas as pd
import sys
import os

# Add project root to path so we can import our modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Import our custom components
from components.kpi_cards import display_kpi_cards
from components.plots import (
    plot_correlation, 
    plot_heatmap, 
    plot_sleep_distribution, 
    plot_activity_trend, 
    plot_day_of_week
)
from src.insights.insight_generator import InsightGenerator

# 1. Page Configuration
st.set_page_config(page_title="Fitness Insights", layout="wide")
st.title("🏃 Fitness Tracker Insights")
st.markdown("Discover the 'Hidden Math' of a healthy lifestyle.")

# 2. Load Data Function
@st.cache_data
def load_data():
    # Define file paths
    daily_path = os.path.join("data", "processed", "final_merged_data.csv")
    hourly_path = os.path.join("data", "processed", "hourly_activity_with_ages.csv")
    
    # Check if files exist
    if not os.path.exists(daily_path):
        return None, None
        
    # Load CSVs
    df_daily = pd.read_csv(daily_path)
    df_hourly = pd.read_csv(hourly_path)
    return df_daily, df_hourly

# 3. Actually Load the Data
df_daily, df_hourly = load_data()

# 4. Main App Layout
if df_daily is not None:
    # --- Section A: KPI Cards ---
    st.divider()
    display_kpi_cards(df_daily)
    st.divider()

    # --- Section B: Core Visualizations (Tabs) ---
    st.subheader("📊 Core Visualizations")
    
    # Create 3 tabs for a cleaner look
    tab1, tab2, tab3 = st.tabs(["Correlations", "Distributions", "Trends"])
    
    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            plot_correlation(df_daily)
        with col2:
            plot_heatmap(df_hourly)
        
    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            plot_sleep_distribution(df_daily)
        with col2:
            plot_day_of_week(df_daily)
            
    with tab3:
        plot_activity_trend(df_daily)

    # --- Section C: Automated Insights ---
    st.divider()
    st.subheader("💡 Key Insights")
    
    with st.container():
        generator = InsightGenerator()
        insights_list = generator.generate_key_insights(df_daily, df_hourly)
        
        for item in insights_list:
            st.markdown(f"### {item}")

else:
    # Error message if data is missing
    st.error("Data not found! Please run 'run_processing.py' first.")