import pandas as pd
from datetime import timedelta

class DataMerger:
    def merge_sleep_and_activity(self, sleep_df, activity_df):
        # Create a copy so we don't change the original data
        sleep_df = sleep_df.copy()
        
        # ---------------------------------------------------------
        # THE FIX: Shift Sleep Date forward by 1 Day
        # If I slept on Jan 1st, I want to see how I walked on Jan 2nd.
        # ---------------------------------------------------------
        sleep_df['Date'] = pd.to_datetime(sleep_df['Date']) + timedelta(days=1)
        sleep_df['Date'] = sleep_df['Date'].dt.date
        
        # Now we merge. 
        # The 'Date' in sleep_df is now actually "The Next Day"
        merged_df = pd.merge(
            sleep_df, 
            activity_df, 
            on=['Id', 'Date'], 
            how='inner'
        )
        
        # Rename columns to be super clear
        merged_df = merged_df.rename(columns={
            'TotalSteps': 'NextDaySteps',
            'Calories': 'NextDayCalories'
        })
        
        return merged_df