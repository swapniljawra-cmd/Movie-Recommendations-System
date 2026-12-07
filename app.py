import streamlit as st
from rec_update_ver_1 import recommend

st.set_page_config(page_title="Movie Recommendation System", layout="centered")

st.title("🎬 Movie Recommendation System")
st.write("Get movie suggestions based on your favorite movie")

movie_name = st.text_input("Enter a movie name:")

if st.button("Recommend"):
    if movie_name:
        recommendations = recommend(movie_name)

        if recommendations:
            st.subheader("Recommended Movies:")
            #for movie in recommendations:
            #    st.write("👉", movie)
		for _, row in recommendations.iterrows():
        else:
            st.error("Movie not found. Try another title.")
    else:
        st.warning("Please enter a movie name.")
