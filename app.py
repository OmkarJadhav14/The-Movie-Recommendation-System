import streamlit as st
import joblib

st.title("The Movie Recommendation System")

movies = joblib.load("movies.joblib","rb")
similarities = joblib.load("similarities.joblib","rb")

def recommend(movie,num):
    movie_idx = movies[movies['title']==movie].index[0]
    recommend = similarities[movie_idx]

    movie_list = sorted(enumerate(recommend),reverse = True,key = lambda x:x[1])[1:(num + 1)]
    for i in movie_list:
        st.write(movies.iloc[i[0]].title)
    return 

movie = movies['title'].values

selected = st.selectbox('Select a movie name:',movie)
no_of_movies = st.slider("How many recommendations do you want?",1,10)

if st.button('Recommend'):
    recommend(selected,no_of_movies)