import pickle


# ---------------------------------------------
# Load Pickle Files
# ---------------------------------------------
def load_model():

    movies = pickle.load(
        open("model/movie_dict.pkl", "rb")
    )

    similarity = pickle.load(
        open("model/similarity.pkl", "rb")
    )

    return movies, similarity


# ---------------------------------------------
# Recommend Movies
# ---------------------------------------------
def recommend(movie_name, movies, similarity):

    try:

        movie_index = movies[
            movies["title"] == movie_name
        ].index[0]

    except IndexError:

        return ["Movie not found."]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    recommended_movies = []

    for movie in movie_list:

        recommended_movies.append(
            movies.iloc[movie[0]].title
        )

    return recommended_movies