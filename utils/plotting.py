import plotly.express as px
import pandas as pd


def plot_clusters(df, labels, title):

    plot_df = df.copy()
    plot_df["Cluster"] = labels.astype(str)

    fig = px.scatter(
        plot_df,
        x="Feature 1",
        y="Feature 2",
        color="Cluster",
        title=title,
        height=700
    )

    return fig