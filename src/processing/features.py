import pandas as pd
import numpy as np

class FeatureEngineer:
    def calculate_sleep_metrics(self, df):
        df = df.copy()
        
        # 1. Sleep Efficiency
        df['SleepEfficiency'] = np.where(
            df['BedMinutes'] > 0, 
            (df['SleepMinutes'] / df['BedMinutes']) * 100, 
            0
        )
        
        # 2. Sleep Quality Score (Weighted Average)
        # Note: Dataset lacks Deep Sleep/Awakenings, so we use Duration & Efficiency
        duration_score = (df['SleepMinutes'] / 540) * 100
        duration_score = duration_score.clip(upper=100)
        
        df['SleepScore'] = (duration_score * 0.7) + (df['SleepEfficiency'] * 0.3)
        
        # 3. Sleep Pattern Segmentation
        conditions = [
            (df['SleepMinutes'] < 360),
            (df['SleepMinutes'] >= 360) & (df['SleepMinutes'] <= 540),
            (df['SleepMinutes'] > 540)
        ]
        labels = ['Short Sleeper', 'Normal Sleeper', 'Long Sleeper']
        df['SleepPattern'] = np.select(conditions, labels, default='Normal Sleeper')
        
        return df

    def add_time_features(self, df):
        df = df.copy()
        df['Date'] = pd.to_datetime(df['Date'])
        
        # 1. Day of Week
        df['DayOfWeek'] = df['Date'].dt.day_name()
        
        # 2. Weekend
        df['IsWeekend'] = df['Date'].dt.dayofweek >= 5
        
        return df

    def calculate_activity_segments(self, df):
        df = df.copy()
        
        # 1. Activity Levels
        conditions = [
            (df['NextDaySteps'] < 5000),
            (df['NextDaySteps'] >= 5000) & (df['NextDaySteps'] <= 10000),
            (df['NextDaySteps'] > 10000)
        ]
        labels = ['Sedentary', 'Active', 'Highly Active']
        df['ActivityLevel'] = np.select(conditions, labels, default='Active')
        
        return df

    # --- NEW FUNCTION FOR ITEM 3 (Time Bins) ---
    def add_hourly_bins(self, hourly_df):
        hourly_df = hourly_df.copy()
        
        # Define bins: Morning (5-11), Afternoon (12-16), Evening (17-21), Night (22-4)
        conditions = [
            (hourly_df['Hour'].between(5, 11)),
            (hourly_df['Hour'].between(12, 16)),
            (hourly_df['Hour'].between(17, 21))
        ]
        labels = ['Morning', 'Afternoon', 'Evening']
        # If none match, it defaults to 'Night'
        hourly_df['TimeBin'] = np.select(conditions, labels, default='Night')
        
        return hourly_df