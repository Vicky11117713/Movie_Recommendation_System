import os
import streamlit as st

from recommender import build_model
from helper import load_model, recommend

# -------------------------------------------------
# Streamlit Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# -------------------------------------------------
# Create model folder if not exists
# -------------------------------------------------

MODEL_DIR = "model"

MOVIE_PKL = os.path.join(
    MODEL_DIR,
    "movie_dict.pkl"
)

SIMILARITY_PKL = os.path.join(
    MODEL_DIR,
    "similarity.pkl"
)

if not os.path.exists(MODEL_DIR):
    os.makedirs(MODEL_DIR)

# -------------------------------------------------
# Build model automatically
# -------------------------------------------------

if (
    not os.path.exists(MOVIE_PKL)
    or
    not os.path.exists(SIMILARITY_PKL)
):

    with st.spinner("Building recommendation model... Please wait."):

        build_model()

    st.success("Recommendation model created successfully!")

# -------------------------------------------------
# Load Model
# -------------------------------------------------

movies, similarity = load_model()

movie_list = movies["title"].values

# -------------------------------------------------
# Sidebar
# -------------------------------------------------

st.sidebar.title("About")

st.sidebar.info(
    """
This project uses **Content Based Movie Recommendation**.

Features Used:

• Genres

• Keywords

• Cast

• Director

• Overview

Algorithm:

✔ CountVectorizer

✔ Cosine Similarity
"""
)

# -------------------------------------------------
# Main UI
# -------------------------------------------------

st.title("🎬 Movie Recommendation System")

st.write(
    "Select a movie and get five similar movie recommendations."
)

selected_movie = st.selectbox(
    "Choose Movie",
    movie_list
)

# -------------------------------------------------
# Recommend Button
# -------------------------------------------------

if st.button("Recommend"):

    recommendations = recommend(
        selected_movie,
        movies,
        similarity
    )

    st.success("Top 5 Recommended Movies")

    for index, movie in enumerate(recommendations, start=1):

        st.markdown(
            f"### {index}. {movie}"
        )

# -------------------------------------------------
# Footer
# -------------------------------------------------

st.markdown("---")

st.caption(
    "Movie Recommendation System | Offline Version | Streamlit + Machine Learning"
)