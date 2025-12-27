import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

class ActivityHeatmap:
    def plot_activity_heatmap(self, df, output_path=None):
        """
        Creates a heatmap showing average steps by Hour of Day and Age Group.
        """
        # 1. Group data by Age and Hour
        # We want the average steps for that specific hour
        heatmap_data = df.groupby(['AgeGroup', 'Hour'])['StepTotal'].mean().reset_index()
        
        # 2. Pivot the table for the heatmap
        # Rows = AgeGroup, Columns = Hour, Values = Steps
        pivot_table = heatmap_data.pivot(index='AgeGroup', columns='Hour', values='StepTotal')
        
        # 3. Draw the Heatmap
        plt.figure(figsize=(12, 6))
        sns.heatmap(
            pivot_table, 
            cmap='RdYlBu_r',  # Red=High Activity, Blue=Low Activity
            annot=False,      # Don't write numbers in every box (too cluttered)
            fmt='.0f'
        )
        
        plt.title('Average Activity Intensity by Time of Day', fontsize=14)
        plt.xlabel('Hour of Day (0-23)')
        plt.ylabel('Age Group')
        
        if output_path:
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"   Saved heatmap to: {output_path}")
            
        plt.close()