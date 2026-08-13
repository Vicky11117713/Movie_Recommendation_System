import os
import ast
import pickle
import pandas as pd

from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ps = PorterStemmer()


# -------------------------------------------------------
# Helper Functions
# -------------------------------------------------------

def convert(text):
    L = []

    for i in ast.literal_eval(text):
        L.append(i["name"])

    return L


def convert_cast(text):
    L = []

    counter = 0

    for i in ast.literal_eval(text):

        if counter != 3:
            L.append(i["name"])
            counter += 1

        else:
            break

    return L


def fetch_director(text):

    L = []

    for i in ast.literal_eval(text):

        if i["job"] == "Director":
            L.append(i["name"])
            break

    return L


def stem(text):

    y = []

    for word in text.split():

        y.append(
            ps.stem(word)
        )

    return " ".join(y)


# -------------------------------------------------------
# Build Recommendation Model
# -------------------------------------------------------

def build_model():

    if not os.path.exists("model"):
        os.makedirs("model")

    movies = pd.read_csv(
        "dataset/tmdb_5000_movies.csv"
    )

    credits = pd.read_csv(
        "dataset/tmdb_5000_credits.csv"
    )

    movies = movies.merge(
        credits,
        on="title"
    )

    movies = movies[
        [
            "movie_id",
            "title",
            "overview",
            "genres",
            "keywords",
            "cast",
            "crew"
        ]
    ]

    movies.dropna(inplace=True)

    movies["genres"] = movies["genres"].apply(convert)

    movies["keywords"] = movies["keywords"].apply(convert)

    movies["cast"] = movies["cast"].apply(convert_cast)

    movies["crew"] = movies["crew"].apply(fetch_director)

    movies["overview"] = movies["overview"].apply(
        lambda x: x.split()
    )
    # -------------------------------------------------------
    # Remove Spaces
    # -------------------------------------------------------

    movies["genres"] = movies["genres"].apply(
        lambda x: [i.replace(" ", "") for i in x]
    )

    movies["keywords"] = movies["keywords"].apply(
        lambda x: [i.replace(" ", "") for i in x]
    )

    movies["cast"] = movies["cast"].apply(
        lambda x: [i.replace(" ", "") for i in x]
    )

    movies["crew"] = movies["crew"].apply(
        lambda x: [i.replace(" ", "") for i in x]
    )

    # -------------------------------------------------------
    # Create Tags
    # -------------------------------------------------------

    movies["tags"] = (
        movies["overview"]
        + movies["genres"]
        + movies["keywords"]
        + movies["cast"]
        + movies["crew"]
    )

    new_df = movies[
        [
            "movie_id",
            "title",
            "tags"
        ]
    ].copy()

    new_df["tags"] = new_df["tags"].apply(
        lambda x: " ".join(x)
    )

    new_df["tags"] = new_df["tags"].apply(
        lambda x: x.lower()
    )

    # -------------------------------------------------------
    # Stemming
    # -------------------------------------------------------

    new_df["tags"] = new_df["tags"].apply(stem)

    # -------------------------------------------------------
    # Vectorization
    # -------------------------------------------------------

    cv = CountVectorizer(
        max_features=5000,
        stop_words="english"
    )

    vectors = cv.fit_transform(
        new_df["tags"]
    ).toarray()

    similarity = cosine_similarity(vectors)

    # -------------------------------------------------------
    # Save Pickle Files
    # -------------------------------------------------------

    with open("model/movie_dict.pkl", "wb") as file:
        pickle.dump(new_df, file)

    with open("model/similarity.pkl", "wb") as file:
        pickle.dump(similarity, file)

    print("=" * 60)
    print("Movie Recommendation Model Built Successfully")
    print("=" * 60)
    print(f"Total Movies : {len(new_df)}")
    print("Files Generated:")
    print("✔ model/movie_dict.pkl")
    print("✔ model/similarity.pkl")
    print("=" * 60)

    return new_df, similarity


# -------------------------------------------------------
# Run Directly
# -------------------------------------------------------

if __name__ == "__main__":
    build_model()