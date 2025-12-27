import pandas as pd
import sys
import os

# This adds the project root to python path so we can import 'config'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from config import settings

class DataLoader:
    def __init__(self):
        self.raw_path = settings.RAW_DATA_DIR
        self.files = settings.FILES

    def load_activity(self):
        # Load the daily activity file
        path = self.raw_path / self.files["activity"]
        if not path.exists():
            print(f"Error: Could not find {path}")
            return None
        
        print(f"Loading activity data...")
        return pd.read_csv(path)

    def load_sleep(self):
        # Load the sleep logs
        path = self.raw_path / self.files["sleep"]
        if not path.exists():
            print(f"Error: Could not find {path}")
            return None
            
        print(f"Loading sleep data...")
        return pd.read_csv(path)

    def load_hourly(self):
        # Load hourly steps for the heatmap
        path = self.raw_path / self.files["hourly_steps"]
        if not path.exists():
            print(f"Error: Could not find {path}")
            return None
            
        print(f"Loading hourly steps...")
        return pd.read_csv(path)

# Quick test to make sure it works when running this file directly
if __name__ == "__main__":
    loader = DataLoader()
    df = loader.load_activity()
    if df is not None:
        print(f"Success! Found {len(df)} rows.")