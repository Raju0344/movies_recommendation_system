import streamlit as st
import pickle
import pandas as pd
import requests

def fetch_poster(movie_id):
    response = requests.get('https://api.themoviedb.org/3/movie/{}?api_key=32991a921811c2da890c08e9781a6968&language=en-US'.format(movie_id))
    data = response.json()
    return "https://image.tmdb.org/t/p/w185/" + data['poster_path']



def recommender(movie):
    movies_idx = movies[movies['title']==movie].index[0]
    distances  = similarity[movies_idx]
    movies_list = sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]
    recommended_movies=[]
    recommended_movies_poster = []
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        # Fetching movie poster
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_poster.append(fetch_poster(movie_id))
    return recommended_movies, recommended_movies_poster

movie_dict = pickle.load(open('movie_dicttt.pkl','rb'))
movies = pd.DataFrame(movie_dict)
similarity = pickle.load(open('similarity.pkl','rb'))

st.title('9_Mech Movie Recommender System')

selecct_movie_name = st.selectbox(
    'Select Your Favorite Movie',
    movies['title'].values)
if st.button('Recommended'):
    names,poster = recommender(selecct_movie_name)
    col1, col2, col3, col4, col5 = st.columns(5)
    list = [col1, col2, col3, col4, col5]
    for i in list:
       with i:
           idx = list.index(i)
           st.text(names[idx])
           st.image(poster[idx])




