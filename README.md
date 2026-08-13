# Movie_Recommendation_System
# 🎬 Movie Recommendation System

A **Content-Based Movie Recommendation System** built with Python and Streamlit. The application recommends the **top 5 movies similar to a selected movie** based on movie content such as genres, keywords, cast, director, and overview.

The recommendation engine uses **NLP-based text processing, CountVectorizer, and Cosine Similarity** to calculate movie similarity.

## 🚀 Features

* 🎥 Select a movie from the available TMDB dataset
* 🤖 Get the top 5 similar movie recommendations
* 🧠 Content-based recommendation approach
* 🔤 Text preprocessing using NLP
* 🌿 Porter Stemming using NLTK
* 📊 Feature extraction using CountVectorizer
* 📐 Similarity calculation using Cosine Similarity
* 🖥️ Interactive Streamlit web interface
* ⚡ Automatically builds the recommendation model when required model files are unavailable
* 🔌 Works locally without requiring an external recommendation API

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **Pandas**
* **NumPy**
* **NLTK**
* **Scikit-learn**
* **Pickle**
* **TMDB 5000 Movies Dataset**

## 🧠 How It Works

The project follows a **content-based filtering** approach.

### 1. Dataset Loading

The system loads two TMDB datasets:

* `tmdb_5000_movies.csv`
* `tmdb_5000_credits.csv`

The datasets are merged using the movie title.

### 2. Feature Selection

The following movie attributes are used:

* Movie overview
* Genres
* Keywords
* Top 3 cast members
* Director

### 3. Data Preprocessing

The project:

* Parses JSON-like dataset fields using `ast.literal_eval`
* Extracts genres and keywords
* Extracts the top 3 cast members
* Extracts the director
* Removes spaces from important tags
* Combines all selected features into a single `tags` field
* Converts text to lowercase
* Applies **Porter Stemming**

### 4. Feature Extraction

The processed movie tags are converted into numerical vectors using:

**CountVectorizer**

with a maximum of 5,000 features and English stop-word removal.

### 5. Similarity Calculation

The system calculates similarity between movies using:

**Cosine Similarity**

Movies with the highest similarity scores are selected as recommendations.

### 6. Recommendation

When a user selects a movie, the application finds the selected movie's similarity scores, sorts them in descending order, and returns the **top 5 most similar movies**.

## 📂 Project Structure

```text
Movie_Recomm_sys/
│
├── app.py
├── recommender.py
├── helper.py
├── generate_pickle.py
├── requirement.txt
├── README.md
│
├── dataset/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
│
├── model/
│   └── # Generated model files
│
└── poster/
    └── # Poster assets
```

> `venv/`, `.env`, Python cache files, and large generated model files should not be uploaded to GitHub.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Vicky11117713/Movie_Recommendation_System.git
```

### 2. Navigate to the project

```bash
cd Movie_Recommendation_System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows / Git Bash:**

```bash
source venv/Scripts/activate
```

**Windows Command Prompt:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install streamlit pandas numpy nltk scikit-learn
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔄 Model Generation

The generated similarity matrix can be very large and is intentionally not stored in the GitHub repository.

When the application starts, it checks whether the required model files exist.

If they are missing, the application automatically runs the model-building pipeline:

```text
TMDB Dataset
     ↓
Data Cleaning
     ↓
Feature Extraction
     ↓
Tag Creation
     ↓
Porter Stemming
     ↓
CountVectorizer
     ↓
Cosine Similarity
     ↓
Model Files
```

The generated files are stored locally inside:

```text
model/
```

This avoids storing the large `similarity.pkl` file in GitHub.

## 📊 Recommendation Pipeline

```text
User selects a movie
        ↓
Find selected movie
        ↓
Retrieve similarity scores
        ↓
Sort movies by similarity
        ↓
Select top 5 results
        ↓
Display recommendations
```

## 📚 Dataset

This project uses the **TMDB 5000 Movies Dataset**, containing movie information such as titles, genres, keywords, cast, crew, and descriptions.

The dataset files used in this project are:

```text
tmdb_5000_movies.csv
tmdb_5000_credits.csv
```

## 💡 Example

If the user selects:

```text
Avatar
```

the system analyzes the movie's content and returns five movies with the highest content similarity scores.

## 🎯 Project Objective

The goal of this project is to demonstrate how **Natural Language Processing and Machine Learning techniques can be applied to build a practical recommendation system**.

The project demonstrates:

* Data preprocessing
* Feature engineering
* NLP
* Text vectorization
* Similarity measurement
* Machine learning-based recommendations
* Streamlit application development

## 🔮 Future Improvements

* Add movie posters and additional movie information
* Improve recommendation quality using TF-IDF or word embeddings
* Add collaborative filtering
* Combine content-based and collaborative filtering into a hybrid recommender
* Add user ratings and personalized recommendations
* Deploy the application online
* Add recommendation explanations

## 👨‍💻 Author

**Vivekanand Chougule**

GitHub:
https://github.com/Vicky11117713

---

⭐ If you find this project useful, consider giving the repository a star!
