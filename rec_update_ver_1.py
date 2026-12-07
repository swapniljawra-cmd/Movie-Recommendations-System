import pandas as pd
import ast
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv("tmdb_5000_movies.csv")
movies.columns = movies.columns.str.lower().str.strip()
movies = movies[['title', 'overview', 'genres']]
movies.dropna(inplace=True)

def extract_genres(genres):
    genres = ast.literal_eval(genres)
    return " ".join([g['name'] for g in genres])

movies['genres'] = movies['genres'].apply(extract_genres)
movies['content'] = movies['overview'] + " " + movies['genres']

tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies['content'])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

indices = pd.Series(movies.index, index=movies['title'].str.lower()).drop_duplicates()

def recommend(movie_title, n=5):
    movie_title = movie_title.lower().strip()
    matches = movies[movies['title'].str.lower().str.contains(movie_title)]
    if movie_title not in indices:
        return []
    idx = indices[movie_title]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:n+1]
    movie_indices = [i[0] for i in sim_scores]
    return movies['title'].iloc[movie_indices].tolist()
