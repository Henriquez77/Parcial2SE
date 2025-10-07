import streamlit as st
import requests

st.title("🗞️ Noticias en tiempo real")

tema = st.text_input("Tema de interés:")
API_KEY = "9aade3d081c84812afe3d5a208d604d2"

if st.button("Buscar noticias"):
    url = f"https://newsapi.org/v2/everything?q={tema}&apiKey={API_KEY}"
    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        for articulo in data["articles"][:5]:
            st.subheader(articulo["title"])
            st.write(articulo["description"])
            st.write(f"[Leer más]({articulo['url']})")
    else:
        st.error("No se pudieron obtener noticias.")
