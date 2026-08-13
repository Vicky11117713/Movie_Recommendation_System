import os
from recommender import build_model


def main():

    print("=" * 60)
    print("Movie Recommendation System")
    print("Generating Pickle Files...")
    print("=" * 60)

    # Create model folder if it doesn't exist
    if not os.path.exists("model"):
        os.makedirs("model")

    # Build model and generate pickle files
    build_model()

    print()
    print("Pickle files generated successfully!")
    print()
    print("Generated Files:")
    print("✔ model/movie_dict.pkl")
    print("✔ model/similarity.pkl")
    print("=" * 60)


if __name__ == "__main__":
    main()