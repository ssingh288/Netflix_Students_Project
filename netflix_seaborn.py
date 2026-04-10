import seaborn as sns
import matplotlib.pyplot as plt


def get_seaborn_observations(df):
    observations = []

    # 1. Count plot — Rating distribution
    fig, ax = plt.subplots(figsize=(10, 4))
    sns.countplot(
        data=df,
        x="rating",
        order=df["rating"].value_counts().index,
        palette="Reds_r",
        ax=ax
    )
    ax.set_title("Distribution of Content Ratings")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Count")
    ax.tick_params(axis="x", rotation=45)
    observations.append(("Content Rating Distribution", fig))

    # 2. Box plot — Movie duration by top ratings
    top_ratings = df["rating"].value_counts().head(6).index
    movies = df[df["duration"].str.contains("min")].copy()
    movies["duration_min"] = movies["duration"].str.replace(" min", "").astype(int)
    movies_filtered = movies[movies["rating"].isin(top_ratings)]

    fig, ax = plt.subplots(figsize=(10, 5))
    sns.boxplot(
        data=movies_filtered,
        x="rating",
        y="duration_min",
        palette="Reds_r",
        ax=ax
    )
    ax.set_title("Movie Duration Spread by Rating")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Duration (minutes)")
    observations.append(("Movie Duration by Rating", fig))

    # 3. Horizontal bar plot — Top 10 countries
    top_countries = (
        df[df["country"] != "Not Given"]["country"]
        .value_counts()
        .head(10)
        .reset_index()
    )
    top_countries.columns = ["Country", "Count"]

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(
        data=top_countries,
        x="Count",
        y="Country",
        palette="Reds_r",
        ax=ax
    )
    ax.set_title("Top 10 Content-Producing Countries")
    ax.set_xlabel("Number of Titles")
    ax.set_ylabel("Country")
    observations.append(("Top 10 Countries by Content", fig))

    return observations
