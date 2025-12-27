import pandas as pd
import os
from src.visualization.correlation_plots import CorrelationPlotter
from src.visualization.heatmaps import ActivityHeatmap

def run_analysis():
    # 1. Define paths
    processed_data_path = "data/processed/final_merged_data.csv"
    hourly_data_path = "data/processed/hourly_activity_with_ages.csv"
    output_dir = "reports/visualizations"
    
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    print("--- Starting Analysis ---")
    
    # 2. Load the processed data
    print("Loading data...")
    if not os.path.exists(processed_data_path):
        print("Error: Run 'run_processing.py' first!")
        return

    df_daily = pd.read_csv(processed_data_path)
    df_hourly = pd.read_csv(hourly_data_path)
    
    # 3. Generate Correlation Plot
    print("\nGenerating Correlation Plot...")
    plotter = CorrelationPlotter()
    r, p = plotter.plot_sleep_vs_steps(
        df_daily, 
        output_path=f"{output_dir}/sleep_vs_steps.png"
    )
    print(f"   Analysis Result: Correlation r = {r:.3f}")
    
    # 4. Generate Heatmap
    print("\nGenerating Activity Heatmap...")
    heatmap = ActivityHeatmap()
    heatmap.plot_activity_heatmap(
        df_hourly,
        output_path=f"{output_dir}/activity_heatmap.png"
    )
    
    print("\n✅ Analysis Complete! Check the 'reports/visualizations' folder.")

if __name__ == "__main__":
    run_analysis()