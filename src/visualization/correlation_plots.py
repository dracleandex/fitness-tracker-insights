import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

class CorrelationPlotter:
    def plot_sleep_vs_steps(self, df, output_path=None):
        """
        Plots the relationship between Sleep Quality (Minutes) and Next Day Steps.
        """
        plt.figure(figsize=(10, 6))
        
        # Calculate the correlation number (r) and p-value
        r, p_value = stats.pearsonr(df['SleepMinutes'], df['TotalSteps'])
        
        # Create the scatter plot with a regression line
        sns.regplot(
            data=df, 
            x='SleepMinutes', 
            y='TotalSteps',
            scatter_kws={'alpha': 0.5}, # Make dots slightly transparent
            line_kws={'color': 'red'}   # Make the trend line red
        )
        
        # Add labels and title
        plt.title(f'Impact of Sleep on Daily Steps\nCorrelation: r={r:.2f} (p={p_value:.3f})', fontsize=14)
        plt.xlabel('Minutes Asleep')
        plt.ylabel('Total Steps Next Day')
        plt.grid(True, alpha=0.3)
        
        # Save the file if a path is provided
        if output_path:
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"   Saved plot to: {output_path}")
            
        plt.close() # Close the plot to free memory
        return r, p_value