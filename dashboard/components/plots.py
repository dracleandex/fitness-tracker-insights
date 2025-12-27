import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

def plot_correlation(df):
    st.subheader("1. Sleep Quality vs. Next-Day Steps")
    
    # Filter clean data
    clean_df = df.dropna(subset=['SleepScore', 'NextDaySteps', 'SleepMinutes'])
    r, p = stats.pearsonr(clean_df['SleepScore'], clean_df['NextDaySteps'])
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Regression Line (Black)
    sns.regplot(
        data=clean_df, x='SleepScore', y='NextDaySteps', 
        scatter=False, color='black', ax=ax
    )
    
    # Scatter Points (Color = Sleep Duration as requested)
    sns.scatterplot(
        data=clean_df, x='SleepScore', y='NextDaySteps',
        hue='SleepMinutes', palette='RdYlGn', # Red=Short, Green=Long
        alpha=0.6, size='SleepMinutes', sizes=(20, 100), ax=ax
    )
    
    ax.set_title(f'Sleep Quality → Next Day Steps (r={r:.3f}, p={p:.3f})')
    ax.set_xlabel("Sleep Quality Score (0-100)")
    ax.set_ylabel("Next Day Total Steps")
    ax.legend(title="Sleep Duration (mins)", loc='upper left')
    ax.grid(True, alpha=0.3)
    
    st.pyplot(fig)

def plot_heatmap(hourly_df):
    st.subheader("2. Hourly Activity Heatmap")
    
    # Pivot: Age vs Hour
    pivot = hourly_df.pivot_table(values='StepTotal', index='AgeGroup', columns='Hour')
    
    fig, ax = plt.subplots(figsize=(12, 5))
    
    # Heatmap with Annotations (Numbers inside cells)
    sns.heatmap(
        pivot, annot=True, fmt='.0f', # Show numbers, no decimals
        cmap='RdYlBu_r', cbar_kws={'label': 'Avg Steps'}, ax=ax
    )
    
    ax.set_title('Average Steps by Hour and Age Group')
    ax.set_xlabel("Hour of Day (0-23)")
    
    st.pyplot(fig)

def plot_sleep_distribution(df):
    st.subheader("3. Sleep Duration Distribution")
    
    # Convert minutes to hours for easier reading
    df['SleepHours'] = df['SleepMinutes'] / 60
    
    fig, ax = plt.subplots(figsize=(10, 5))
    
    # Histogram
    sns.histplot(data=df, x='SleepHours', bins=20, kde=True, color='skyblue', ax=ax)
    
    # Reference Lines (7-9 hours)
    ax.axvline(7, color='green', linestyle='--', label='Recommended Min (7h)')
    ax.axvline(9, color='green', linestyle='--', label='Recommended Max (9h)')
    
    ax.set_title("How much are users sleeping?")
    ax.set_xlabel("Hours of Sleep")
    ax.legend()
    
    st.pyplot(fig)

def plot_activity_trend(df):
    st.subheader("4. Activity Trends Over Time")
    
    # Group by Date to get daily average across all users
    daily_avg = df.groupby('Date')['NextDaySteps'].mean().reset_index()
    daily_avg['Date'] = pd.to_datetime(daily_avg['Date'])
    
    # Calculate 7-Day Rolling Average
    daily_avg['RollingAvg'] = daily_avg['NextDaySteps'].rolling(window=7).mean()
    
    fig, ax = plt.subplots(figsize=(10, 5))
    
    # Raw Daily Average (Light Gray)
    sns.lineplot(data=daily_avg, x='Date', y='NextDaySteps', color='lightgray', label='Daily Avg', ax=ax)
    
    # Rolling Average (Blue)
    sns.lineplot(data=daily_avg, x='Date', y='RollingAvg', color='blue', linewidth=2, label='7-Day Rolling Avg', ax=ax)
    
    ax.set_title("Steps Over Time (Smoothed)")
    ax.set_ylabel("Average Steps")
    ax.grid(True, alpha=0.3)
    
    st.pyplot(fig)

def plot_day_of_week(df):
    st.subheader("5. Activity by Day of Week")
    
    # Enforce correct order (Mon -> Sun)
    order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Box Plot
    sns.boxplot(
        data=df, x='DayOfWeek', y='NextDaySteps', 
        order=order, palette='coolwarm', ax=ax
    )
    
    ax.set_title("Weekday vs. Weekend Activity")
    ax.set_ylabel("Steps")
    ax.grid(True, axis='y', alpha=0.3)
    
    st.pyplot(fig)