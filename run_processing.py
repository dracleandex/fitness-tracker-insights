from src.data.loader import DataLoader
from src.processing.cleaner import DataCleaner
from src.processing.age_grouper import AgeGrouper
from src.processing.merger import DataMerger
from src.processing.features import FeatureEngineer
import os

def process_data():
    # 1. Load Data
    print("Loading data...")
    loader = DataLoader()
    activity = loader.load_activity()
    sleep = loader.load_sleep()
    hourly = loader.load_hourly()

    if activity is None or sleep is None:
        print("Stopping due to missing files.")
        return

    # 2. Clean Data
    print("Cleaning data (removing duplicates, outliers)...")
    cleaner = DataCleaner()
    activity_clean = cleaner.clean_activity(activity)
    sleep_clean = cleaner.clean_sleep(sleep)
    hourly_clean = cleaner.clean_hourly(hourly)

    # 3. Add Ages (Synthetic)
    print("Generating age groups...")
    grouper = AgeGrouper()
    activity_with_ages = grouper.assign_age_groups(activity_clean)
    hourly_with_ages = grouper.assign_age_groups(hourly_clean)

    # 4. Merge Data (Next Day Logic)
    print("Merging datasets (Sleep Day -> Next Day Activity)...")
    merger = DataMerger()
    merged_df = merger.merge_sleep_and_activity(sleep_clean, activity_with_ages)
    
    # 5. Feature Engineering ("The Hidden Math")
    print("Calculating advanced features...")
    engineer = FeatureEngineer()
    
    # 5a. Daily Features (Sleep Score, Efficiency, Segments)
    merged_df = engineer.calculate_sleep_metrics(merged_df)
    merged_df = engineer.add_time_features(merged_df)
    merged_df = engineer.calculate_activity_segments(merged_df)
    
    # 5b. Hourly Features (Time Bins: Morning, Afternoon, etc.)
    hourly_with_ages = engineer.add_hourly_bins(hourly_with_ages)

    # 6. Save Processed Data
    output_path = "data/processed/final_merged_data.csv"
    merged_df.to_csv(output_path, index=False)
    
    hourly_path = "data/processed/hourly_activity_with_ages.csv"
    hourly_with_ages.to_csv(hourly_path, index=False)

    print(f"\n✅ Success! Processed data saved to:")
    print(f"   1. {output_path}")
    print(f"   2. {hourly_path}")
    print("\n   Features Added:")
    print("   - SleepScore, SleepEfficiency, SleepPattern")
    print("   - ActivityLevel, TimeBin (Morning/Evening/etc.)")

if __name__ == "__main__":
    process_data()