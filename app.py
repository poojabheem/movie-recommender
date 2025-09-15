import pandas as pd
from src.recommender import MovieRecommender

# Load data
ratings = pd.read_csv("data/ratings.csv")
movies = pd.read_csv("data/movies.csv")

# Initialize recommender
recommender = MovieRecommender(ratings, movies)

# Example: recommend movies similar to Toy Story (movieId=1)
print("🎬 Recommendations for 'Toy Story (1995)':")
print(recommender.recommend(movie_id=1, top_n=5))
