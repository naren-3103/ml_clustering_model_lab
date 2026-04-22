# This utility file contains functions for creating visualizations of clustering results.
# It provides a standardized way to plot clustered data using Plotly for interactive scatter plots.

# Import Plotly Express for plotting and pandas for data manipulation
import plotly.express as px
import pandas as pd

# Function to create a scatter plot of clustered data
def plot_clusters(df, labels, title):
    # Create a copy of the dataframe to avoid modifying the original
    plot_df = df.copy()

    # Add cluster labels as a string column for coloring in the plot
    plot_df["Cluster"] = labels.astype(str)

    # Create an interactive scatter plot using Plotly Express
    fig = px.scatter(
        plot_df,
        x="Feature 1",  # X-axis feature
        y="Feature 2",  # Y-axis feature
        color="Cluster",  # Color points by cluster
        title=title,  # Plot title
        height=700  # Plot height
    )

    # Return the figure object
    return fig