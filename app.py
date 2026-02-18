import streamlit as st
import pickle
import joblib
import requests

# Load full dataframe
movie_df = pickle.load(open('movies.pkl', 'rb'))

# Load top 5 dictionary
similar_movies = joblib.load('similar_movies.pkl')

# Only titles for dropdown
movie_titles = movie_df['title'].values


# ----------- Poster Fetch Function ----------- #
def fetch_poster(movie_title):
    url = f"http://www.omdbapi.com/?t={movie_title}&apikey=32ecc2a4"
    data = requests.get(url).json()
    return data.get('Poster')


# ----------- Recommendation Logic ----------- #
def recommend(movie):
    movie_index = movie_df[movie_df['title'] == movie].index[0]
    
    recommended_movies = []
    for idx in similar_movies[movie_index]:
        title = movie_df.iloc[idx]['title']
        poster = fetch_poster(title)
        recommended_movies.append((title, poster))
    
    return recommended_movies


# ----------- Streamlit UI ----------- #
st.title("Movie Recommender System 🎬")

selected_movie = st.selectbox("Select a movie", movie_titles)

#when recommend button is clicked then it will call the recommend function and display the recommended movies with their posters
if st.button("Recommend"):
    recommendations = recommend(selected_movie)

    cols = st.columns(5)   

    for col, (title, poster) in zip(cols, recommendations):
        with col:
            if poster and poster != "N/A":
                st.image(poster)
            st.caption(title)

