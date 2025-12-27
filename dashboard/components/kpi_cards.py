import streamlit as st

def display_kpi_cards(df):
    # UPDATED: Use 'NextDaySteps' instead of 'TotalSteps'
    # We use .get() just in case the column name varies, to prevent crashing
    if 'NextDaySteps' in df.columns:
        avg_steps = df['NextDaySteps'].mean()
    else:
        avg_steps = df['TotalSteps'].mean()
        
    avg_sleep = df['SleepMinutes'].mean() / 60 # Convert to hours
    
    # Create 3 columns for the layout
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Avg Next Day Steps", f"{avg_steps:,.0f}")
        
    with col2:
        st.metric("Avg Sleep Duration", f"{avg_sleep:.1f} hrs")
        
    with col3:
        # Calculate percentage of "Good Sleep" days (>7 hours / 420 mins)
        good_sleep_pct = (df[df['SleepMinutes'] >= 420].shape[0] / df.shape[0]) * 100
        st.metric("Good Sleep Days", f"{good_sleep_pct:.0f}%")