import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

class MovieRecommender:
    def __init__(self, ratings_df, movies_df):
        self.ratings = ratings_df
        self.movies = movies_df
        self.user_item_matrix = None
        self.similarity_matrix = None

    def build_user_item_matrix(self):
        # Create matrix: rows=users, cols=movies
        self.user_item_matrix = self.ratings.pivot_table(
            index="userId", columns="movieId", values="rating"
        ).fillna(0)
        return self.user_item_matrix

    def compute_similarity(self):
        # Cosine similarity between movies
        if self.user_item_matrix is None:
            self.build_user_item_matrix()
        self.similarity_matrix = cosine_similarity(self.user_item_matrix.T)
        return self.similarity_matrix

    def recommend(self, movie_id, top_n=5):
        # Recommend movies similar to movie_id
        if self.similarity_matrix is None:
            self.compute_similarity()

        movie_index = list(self.user_item_matrix.columns).index(movie_id)
        similarity_scores = self.similarity_matrix[movie_index]

        similar_indices = similarity_scores.argsort()[::-1][1:top_n+1]
        similar_movie_ids = [self.user_item_matrix.columns[i] for i in similar_indices]

        return self.movies[self.movies["movieId"].isin(similar_movie_ids)][["title"]]
