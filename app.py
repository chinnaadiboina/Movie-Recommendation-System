from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv(Path(__file__).with_name("movies.csv")).fillna("")


def recommend(title, limit=5):
    def metadata(row):
        people = [name.replace(" ", "_") for name in row.cast.split("|") + [row.director]]
        return " ".join([row.genres, row.keywords, *people])

    vectors = TfidfVectorizer().fit_transform(movies.apply(metadata, axis=1))
    idx = movies.index[movies.title == title][0]
    scores = cosine_similarity(vectors[idx], vectors)[0]
    scores[idx] = -1
    order = np.argsort(-scores, kind="stable")
    return movies.assign(score=scores).iloc[order[scores[order] > 0][:limit]]


if __name__ == "__main__":
    import streamlit as st
    st.title("Find your next movie")
    title = st.selectbox("Choose a movie you enjoyed", movies.title)
    count = st.slider("Maximum suggestions", 1, 8, 5)
    st.caption("Similarity compares genres, cast, keywords and director. Only positive matches appear.")
    results = recommend(title, count)
    if results.empty:
        st.info("No shared features in this catalog.")
    for row in results.itertuples():
        st.subheader(row.title)
        st.caption(f"{row.genres.title()} · {row.director} · Similarity {row.score:.2f}")
        st.write(row.cast.replace("|", " · "))
