import streamlit as st
import pickle
import requests

def fetch_poster(movie_id):
   url = 'https://api.themoviedb.org/3/movie/{}?api_key=fbc519c4d39a3e0ef36b8b8edf8e6246&language=en-US'.format(movie_id)
   data = requests.get(url)  # 10 seconds is a good starting point
   data = data.json()
   poster_path = data['poster_path']
   full_path =  "https://image.tmdb.org/t/p/w500/" + poster_path
   return full_path


def recommend(movie):
    index = new_movies[new_movies['title'] == movie].index[0]
    distances= sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])

    recommended_movies_names = []
    recommended_movies_posters = []
    for i in distances[1:6]:
        movie_id = new_movies.iloc[i[0]].movie_id
        recommended_movies_posters.append(fetch_poster(movie_id))
        recommended_movies_names.append(new_movies.iloc[i[0]].title)
    return recommended_movies_names, recommended_movies_posters


new_movies = pickle.load(open('movies.pkl','rb'))  
movies_list = new_movies['title'].values

similarity = pickle.load(open('similarity.pkl','rb'))


st.title('🎬 Movie Recommender System')

selected_movie_name = st.selectbox(
    'Choose a movie',
    movies_list)

if st.button('show Recommendation'):
    recommended_movies_names, recommended_movies_posters= recommend(selected_movie_name)

    col1, col2,col3,col4,col5 = st.columns(5)
    with col1:
        st.text(recommended_movies_names[0])
        st.image(recommended_movies_posters[0])
    with col2:
        st.text(recommended_movies_names[1])
        st.image(recommended_movies_posters[1])
    with col3:
        st.text(recommended_movies_names[2])
        st.image(recommended_movies_posters[2])

    with col4:
        st.text(recommended_movies_names[3])
        st.image(recommended_movies_posters[3])

    with col5:
        st.text(recommended_movies_names[4])
        st.image(recommended_movies_posters[4])