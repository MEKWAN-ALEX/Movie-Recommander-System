import streamlit as st
import pickle 
import pandas as pd

def recommand(movie):
    movie_index=movies[movies['title']==movie].index[0]
    distance=similarity[movie_index]
    movie_list=sorted(list(enumerate(distance)),reverse=True,key=lambda x: x[1])[1:6]
    recommand_movie=[]
    for i in movie_list:
        recommand_movie.append(movies.iloc[i[0]].title)
    return recommand_movie

with open('movie_dict.pkl','rb') as f:
    movie_dict = pickle.load(f)
movies = pd.DataFrame(movie_dict)
with open('similarity.pkl','rb') as f:
    similarity = pickle.load(f)

st.title("Movie Recommander System")

selected_movie_name = st.selectbox(
    "How would you like to be contacted?",
    movies['title']
)
if st.button("Recommand",type="primary"):
    recommandations = recommand(selected_movie_name)
    for i in recommandations:
        st.write(i)