import streamlit as st
import pandas as pd
from netflix_pandas import get_observations
from netflix_numpy import get_numpy_observations
from netflix_matplotlib import get_matplotlib_observations
from netflix_seaborn import get_seaborn_observations
from netflix_recommendation import prepare, recommend

df = pd.read_csv("netflix1.csv")
total = len(df)

st.title("Netflix Dataset — Key Observations")

# --- Pandas Section ---
st.header("Pandas Observations")
st.caption("Pandas helps us here by grouping, filtering, and counting rows using value_counts(), groupby(), and boolean indexing — making it easy to summarize categorical data like type, rating, and country.")

# 1. Content type split
st.subheader("1. Movies vs TV Shows")
type_df = df["type"].value_counts().reset_index()
type_df.columns = ["Type", "Count"]
type_df["Percentage"] = (type_df["Count"] / total * 100).round(1).astype(str) + "%"
st.dataframe(type_df, use_container_width=True)

# 2. Rating distribution
st.subheader("2. Content Ratings")
rating_df = df["rating"].value_counts().reset_index()
rating_df.columns = ["Rating", "Count"]
rating_df["Percentage"] = (rating_df["Count"] / total * 100).round(1).astype(str) + "%"
st.dataframe(rating_df, use_container_width=True)

# 3. Top content-producing countries
st.subheader("3. Top 10 Content-Producing Countries")
country_df = df[df["country"] != "Not Given"]["country"].value_counts().head(10).reset_index()
country_df.columns = ["Country", "Count"]
country_df["Percentage"] = (country_df["Count"] / total * 100).round(1).astype(str) + "%"
st.dataframe(country_df, use_container_width=True)

# --- NumPy Section (revealed after button click) ---
st.divider()

if "show_numpy" not in st.session_state:
    st.session_state.show_numpy = False

if not st.session_state.show_numpy:
    if st.button("Show NumPy Observations"):
        st.session_state.show_numpy = True
        st.rerun()
else:
    st.header("NumPy Observations")
    st.caption("NumPy helps us here by operating directly on raw arrays — using np.mean/std/min/max for fast statistics, np.where for vectorized categorization, and np.histogram for binning data into decades, all without loops.")

    numpy_obs = get_numpy_observations(df)
    for i, (title, table) in enumerate(numpy_obs, 1):
        st.subheader(f"{i}. {title}")
        st.dataframe(table, use_container_width=True)

# --- Matplotlib Section ---
st.divider()

if "show_matplotlib" not in st.session_state:
    st.session_state.show_matplotlib = False

if not st.session_state.show_matplotlib:
    if st.button("Show Matplotlib Observations"):
        st.session_state.show_matplotlib = True
        st.rerun()
else:
    st.header("Matplotlib Observations")
    st.caption("Matplotlib gives us full control over every chart element — axes, colors, labels, and layout. It builds charts from scratch using figures and axes objects, making it ideal for precise, customized static visualizations.")

    mpl_obs = get_matplotlib_observations(df)
    for i, (title, fig) in enumerate(mpl_obs, 1):
        st.subheader(f"{i}. {title}")
        st.pyplot(fig)

# --- Seaborn Section ---
st.divider()

if "show_seaborn" not in st.session_state:
    st.session_state.show_seaborn = False

if not st.session_state.show_seaborn:
    if st.button("Show Seaborn Observations"):
        st.session_state.show_seaborn = True
        st.rerun()
else:
    st.header("Seaborn Observations")
    st.caption("Seaborn is built on top of Matplotlib and understands DataFrames natively. It produces statistically-rich charts like boxplots and countplots in fewer lines of code, with built-in themes and color palettes.")

    sns_obs = get_seaborn_observations(df)
    for i, (title, fig) in enumerate(sns_obs, 1):
        st.subheader(f"{i}. {title}")
        st.pyplot(fig)

# --- Recommendation Section ---
st.divider()

if "show_rec" not in st.session_state:
    st.session_state.show_rec = False

if not st.session_state.show_rec:
    if st.button("Show Recommendation Engine"):
        st.session_state.show_rec = True
        st.rerun()
else:
    st.header("Netflix Recommendation Engine")
    st.caption(
        "Rule-based scoring from the notebook: **score = (genre overlap × 2) − (year difference × 0.05)**. "
        "Only titles of the same type (Movie / TV Show) are compared. "
        "Genre match is the strongest signal; a small penalty is applied the further apart the release years are."
    )

    df_rec = prepare(df)

    all_titles = sorted(df_rec["title"].unique().tolist())
    selected_title = st.selectbox("Select a Netflix title:", options=all_titles)
    top_n = st.slider("Number of recommendations:", min_value=5, max_value=30, value=5)

    if selected_title:
        row = df_rec[df_rec["title"] == selected_title].iloc[0]

        st.subheader("Selected Title")
        card = "<div style='background:#f0f2f6; padding:12px 16px; border-radius:8px; display:flex; gap:32px; flex-wrap:wrap;'>"
        for label, value in [
            ("Title",        row["title"]),
            ("Type",         row["type"]),
            ("Release Year", row["release_year"]),
            ("Rating",       row["rating"]),
            ("Genres",       row["listed_in"]),
        ]:
            card += f"<span><b>{label}:</b> {value}</span>"
        card += "</div>"
        st.markdown(card, unsafe_allow_html=True)

        st.subheader(f"Top {top_n} Recommendations")
        results = recommend(df_rec, selected_title, top_n=top_n)
        st.dataframe(results, use_container_width=True)
