import pandas as pd
def get_observations(df):
    obs = []

    # 1. Content type split
    counts = df["type"].value_counts()
    total = len(df)
    obs.append(
        f"Netflix is movie-dominant: {counts['Movie']} movies "
        f"({counts['Movie']/total*100:.1f}%) vs {counts['TV Show']} TV shows "
        f"({counts['TV Show']/total*100:.1f}%)."
    )

    # 2. Adult content dominates ratings
    top_rating = df["rating"].value_counts().idxmax()
    top_rating_count = df["rating"].value_counts().max()
    obs.append(
        f"Adult content dominates: '{top_rating}' is the most common rating "
        f"with {top_rating_count} titles ({top_rating_count/total*100:.1f}% of catalog)."
    )

    # 3. US produces the most content, excluding "Not Given"
    country_counts = df[df["country"] != "Not Given"]["country"].value_counts()
    top_country, top_count = country_counts.idxmax(), country_counts.max()
    obs.append(
        f"The US leads production: '{top_country}' accounts for {top_count} titles "
        f"({top_count/total*100:.1f}% of catalog), far ahead of #2 '{country_counts.index[1]}' "
        f"with {country_counts.iloc[1]}."
    )

    return obs


if __name__ == "__main__":
    df = pd.read_csv("netflix1.csv")
    for o in get_observations(df):
        print(o)
