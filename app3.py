import streamlit as st
import requests

st.title("💰 Precio de Criptomonedas")

cripto = st.text_input("Escriba la criptomoneda (ej: bitcoin, ethereum):")

if st.button("Ver precio"):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={cripto.lower()}&vs_currencies=usd"
    response = requests.get(url)
    data = response.json()

    if cripto.lower() in data:
        precio = data[cripto.lower()]["usd"]
        st.success(f"El precio actual de {cripto} es ${precio} USD")
    else:
        st.error("Criptomoneda no encontrada.")
