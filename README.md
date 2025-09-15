# 🎬 Movie Recommendation System

A simple yet powerful **Movie Recommendation System** built with **Python, Pandas, and scikit-learn**.  
This project uses **collaborative filtering with cosine similarity** to suggest movies that are most similar to a user’s favorite choice.

---

## 📌 Project Overview
Recommendation systems are widely used in platforms like **Netflix, Amazon, and YouTube** to personalize user experiences.  
In this project, I implemented a **movie similarity-based recommender** using user ratings from the **MovieLens dataset**.

The system works by:
1. Building a **user-item ratings matrix**.
2. Computing **cosine similarity** between movies.
3. Suggesting the **Top-N similar movies** for a given movie.

---

## 🛠️ Tech Stack
- **Python 3.x**
- **Pandas** – data preprocessing & matrix creation  
- **scikit-learn** – cosine similarity computation  
- **Jupyter Notebook** – exploration & testing  

---

## 📂 Project Structure
movie-recommender/
│
├── data/
│ ├── movies.csv # movie metadata
│ └── ratings.csv # user ratings
│
├── notebooks/
│ └── exploration.ipynb # data exploration
│
├── src/
│ ├── data_loader.py # load & preprocess data
│ ├── recommender.py # recommendation engine
│ └── utils.py # helper functions
│
├── app.py # main script to run the recommender
├── requirements.txt # dependencies
└── README.md # project documentation

---

## 🚀 How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/poojabheem/movie-recommender.git
   cd movie-recommender
Create virtual environment (optional but recommended):

python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
Install dependencies:

pip install -r requirements.txt
Run the app:

python app.py
📊 Example Output
🎬 Recommendations for 'Toy Story (1995)':
                   title
0            Jumanji (1995)
1   Grumpier Old Men (1995)
2   Waiting to Exhale (1995)
3  Father of the Bride II (1995)
4           Heat (1995)
📚 Dataset
The project uses the MovieLens dataset (small, ~100k ratings).
You can download it from: https://grouplens.org/datasets/movielens/

🔮 Future Enhancements
Add a Streamlit web app frontend for interactive use.

Support user-based collaborative filtering.

Integrate content-based filtering (genres, tags, etc.) for hybrid recommendations.

Deploy the model on Heroku or AWS for live demos