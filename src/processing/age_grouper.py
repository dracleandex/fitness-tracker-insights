import pandas as pd
import numpy as np

class AgeGrouper:
    def assign_age_groups(self, df):
        # We need to assign ages to Users, not rows. 
        # So we get the unique list of User IDs first.
        unique_users = df['Id'].unique()
        
        # Create a dictionary: UserID -> Random Age Group
        user_ages = {}
        age_groups = ['18-25', '26-35', '36-45', '46-60']
        
        # Set a seed so the "random" ages stay the same every time we run it
        np.random.seed(42)
        
        for user in unique_users:
            user_ages[user] = np.random.choice(age_groups)
            
        # Map these ages back to the original dataframe
        df['AgeGroup'] = df['Id'].map(user_ages)
        
        return df