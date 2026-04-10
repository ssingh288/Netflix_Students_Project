import numpy as np
import pandas as pd


def get_numpy_observations(df):
    observations = []

    # Extract movie durations as a numpy array
    movie_durations = (
        df[df["duration"].str.contains("min")]["duration"]
        .str.replace(" min", "")
        .astype(int)
        .to_numpy()
    )

    # 1. Movie duration statistics using numpy
    stats_df = pd.DataFrame([{
        "Metric": "Mean Duration",
        "Value": f"{np.mean(movie_durations):.1f} min"
    }, {
        "Metric": "Median Duration",
        "Value": f"{np.median(movie_durations):.1f} min"
    }, {
        "Metric": "Std Deviation",
        "Value": f"{np.std(movie_durations):.1f} min"
    }, {
        "Metric": "Shortest Movie",
        "Value": f"{np.min(movie_durations)} min"
    }, {
        "Metric": "Longest Movie",
        "Value": f"{np.max(movie_durations)} min"
    }])
    observations.append(("Movie Duration Statistics", stats_df))

    # 2. Duration categories using np.where
    categories = np.where(
        movie_durations < 90, "Short (< 90 min)",
        np.where(movie_durations <= 120, "Medium (90–120 min)", "Long (> 120 min)")
    )
    unique, counts = np.unique(categories, return_counts=True)
    total = len(movie_durations)
    category_df = pd.DataFrame({
        "Category": unique,
        "Count": counts,
        "Percentage": [f"{c/total*100:.1f}%" for c in counts]
    }).sort_values("Count", ascending=False).reset_index(drop=True)
    observations.append(("Movie Length Categories (via np.where)", category_df))

    # 3. Release decade distribution using numpy binning
    years = df["release_year"].to_numpy()
    bins = np.arange(1920, 2030, 10)
    counts, edges = np.histogram(years, bins=bins)
    decade_df = pd.DataFrame({
        "Decade": [f"{e}s" for e in edges[:-1]],
        "Count": counts
    })
    decade_df = decade_df[decade_df["Count"] > 0].reset_index(drop=True)
    observations.append(("Content Released Per Decade (via np.histogram)", decade_df))

    return observations
