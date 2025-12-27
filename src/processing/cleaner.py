import pandas as pd
import sys
import os

# Add project root to path to import config
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from config import settings

class DataCleaner:
    def clean_activity(self, df):
        df = df.copy()
        
        # 1. Duplicates: Remove duplicate user-date pairs
        df = df.drop_duplicates(subset=['Id', 'ActivityDate'], keep='last')
        
        # 2. Data Types: Fix dates
        df['ActivityDate'] = pd.to_datetime(df['ActivityDate'], errors='coerce')
        df['Date'] = df['ActivityDate'].dt.date
        
        # 3. Missing Values: Fill missing steps with 0
        df['TotalSteps'] = df['TotalSteps'].fillna(0)
        
        # 4. Outliers: Remove Steps > 50,000 (likely sensor error)
        # Using the setting we defined earlier
        df = df[df['TotalSteps'] <= settings.MAX_STEPS_THRESHOLD]
        
        return df

    def clean_sleep(self, df):
        df = df.copy()
        
        # 1. Duplicates
        df = df.drop_duplicates(subset=['Id', 'SleepDay'], keep='last')
        
        # 2. Data Types
        df['SleepDay'] = pd.to_datetime(df['SleepDay'], errors='coerce')
        df['Date'] = df['SleepDay'].dt.date
        
        # Rename columns for clarity
        df = df.rename(columns={
            'TotalMinutesAsleep': 'SleepMinutes',
            'TotalTimeInBed': 'BedMinutes'
        })
        
        # 3. Outliers: Remove sleep < 1 hour (naps/errors) or > 16 hours
        # We use the MIN_SLEEP_DURATION from settings (60 mins)
        df = df[df['SleepMinutes'] >= settings.MIN_SLEEP_DURATION]
        df = df[df['SleepMinutes'] <= 960] # 16 hours * 60 mins
        
        return df

    def clean_hourly(self, df):
        df = df.copy()
        
        # 1. Data Types
        df['ActivityHour'] = pd.to_datetime(df['ActivityHour'], errors='coerce')
        df['Hour'] = df['ActivityHour'].dt.hour
        
        # 2. Duplicates
        df = df.drop_duplicates(subset=['Id', 'ActivityHour'])
        
        return df