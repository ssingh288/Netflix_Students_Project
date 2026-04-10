import pandas as pd


def prepare(df):
    """Clean genres into lists — must be called once before recommend()."""
    df_rec = df.copy()
    df_rec["genres_list"] = (
        df_rec["listed_in"]
        .fillna("")
        .str.split(",")
        .apply(lambda x: [g.strip().lower() for g in x])
    )
    return df_rec


def recommend(df_rec, title, top_n=10):
    """
    Rule-based recommendation using the scoring formula from the notebook:

        score = (genre_overlap × 2) − (year_diff × 0.05)

    - genre_overlap : number of genres shared between input and candidate
                      weighted ×2 because genre match is the strongest signal
    - year_diff     : absolute difference in release years
                      penalised ×0.05 — small nudge toward similar era titles
    - Only titles of the same type (Movie / TV Show) are considered
    """
    base_match = df_rec[df_rec["title"] == title]
    if base_match.empty:
        return None  # caller handles "not found"

    base = base_match.iloc[0]
    base_genres = set(base["genres_list"])

    candidates = []
    for _, row in df_rec.iterrows():
        if row["title"] == title:
            continue
        if row["type"] != base["type"]:
            continue

        genre_overlap = len(base_genres.intersection(set(row["genres_list"])))
        year_diff = abs(row["release_year"] - base["release_year"])
        score = genre_overlap * 2 - year_diff * 0.05

        candidates.append({
            "Title":        row["title"],
            "Type":         row["type"],
            "Genres":       row["listed_in"],
            "Release Year": row["release_year"],
            "Rating":       row["rating"],
            "Score":        round(score, 2),
        })

    candidates_df = (
        pd.DataFrame(candidates)
        .sort_values("Score", ascending=False)
        .head(top_n)
        .reset_index(drop=True)
    )
    candidates_df.index += 1  # rank from 1
    return candidates_df
