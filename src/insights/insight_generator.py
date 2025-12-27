import pandas as pd
from scipy import stats

class InsightGenerator:
    def generate_key_insights(self, df_daily, df_hourly):
        insights = []
        
        # --- INSIGHT 1: Sleep vs Steps Difference ---
        # Calculate avg steps for good sleepers (> 7 hours / 420 mins) vs bad sleepers
        good_sleep_steps = df_daily[df_daily['SleepMinutes'] >= 420]['NextDaySteps'].mean()
        bad_sleep_steps = df_daily[df_daily['SleepMinutes'] < 420]['NextDaySteps'].mean()
        
        if pd.notna(good_sleep_steps) and pd.notna(bad_sleep_steps):
            diff = int(good_sleep_steps - bad_sleep_steps)
            icon = "🌙"
            text = f"Better sleep (>7hrs) = **{diff:,} more steps** next day"
            insights.append(f"{icon} {text}")
            
        # --- INSIGHT 2: Peak Activity Overall ---
        # Find the hour with highest steps across everyone
        peak_hour = df_hourly.groupby('Hour')['StepTotal'].mean().idxmax()
        # Convert to AM/PM
        peak_time = pd.to_datetime(f"{peak_hour}:00", format="%H:%M").strftime("%I %p").lstrip('0')
        insights.append(f"🏃 Peak activity: **{peak_time}** across all age groups")
        
        # --- INSIGHT 3: Correlation Stats ---
        # Calculate r and p value
        clean_df = df_daily.dropna(subset=['SleepMinutes', 'NextDaySteps'])
        r, p = stats.pearsonr(clean_df['SleepMinutes'], clean_df['NextDaySteps'])
        
        strength = "Strong" if r > 0.4 else "Moderate" if r > 0.2 else "Weak"
        p_text = "p<0.001" if p < 0.001 else f"p={p:.3f}"
        insights.append(f"📈 {strength} correlation (**r={r:.2f}**, {p_text})")
        
        # --- INSIGHT 4: Older Adults Pattern ---
        # Check specific age group (e.g., 46-60)
        older_adults = df_hourly[df_hourly['AgeGroup'] == '46-60']
        if not older_adults.empty:
            old_peak = older_adults.groupby('Hour')['StepTotal'].mean().idxmax()
            old_time = pd.to_datetime(f"{old_peak}:00", format="%H:%M").strftime("%I %p").lstrip('0')
            insights.append(f"👴 Older adults (46-60) most active at **{old_time}**")
        else:
            insights.append("👴 Age group data insufficient for specific pattern analysis")
            
        return insights