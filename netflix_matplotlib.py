import matplotlib.pyplot as plt


def get_matplotlib_observations(df):
    observations = []

    # 1. Bar chart — Movies vs TV Shows
    fig, ax = plt.subplots()
    type_counts = df["type"].value_counts()
    ax.bar(type_counts.index, type_counts.values, color=["#e50914", "#221f1f"])
    ax.set_title("Movies vs TV Shows on Netflix")
    ax.set_xlabel("Content Type")
    ax.set_ylabel("Number of Titles")
    for i, v in enumerate(type_counts.values):
        ax.text(i, v + 30, str(v), ha="center", fontweight="bold")
    observations.append(("Movies vs TV Shows", fig))

    # 2. Line chart — Content growth over release years
    fig, ax = plt.subplots(figsize=(10, 4))
    content_per_year = df.groupby("release_year").size()
    ax.plot(content_per_year.index, content_per_year.values, color="#e50914", linewidth=2)
    ax.set_title("Netflix Content Growth Over Release Years")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Number of Titles")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    observations.append(("Content Growth Over Time", fig))

    # 3. Histogram — Movie duration distribution
    fig, ax = plt.subplots()
    movie_durations = (
        df[df["duration"].str.contains("min")]["duration"]
        .str.replace(" min", "")
        .astype(int)
    )
    ax.hist(movie_durations, bins=20, color="#e50914", edgecolor="black")
    ax.set_title("Distribution of Movie Durations")
    ax.set_xlabel("Duration (minutes)")
    ax.set_ylabel("Number of Movies")
    observations.append(("Movie Duration Distribution", fig))

    return observations
