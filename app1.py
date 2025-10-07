import streamlit as st
import requests

st.title("💱 Conversor de Moneda en Tiempo Real")

moneda_base = st.text_input("Moneda base (ej: USD):")
moneda_destino = st.text_input("Convertir a (ej: EUR):")
cantidad = st.number_input("Cantidad:", min_value=0.0, value=1.0)

if st.button("Convertir"):
    if moneda_base and moneda_destino:
        url = f"https://api.exchangerate-api.com/v4/latest/{moneda_base.upper()}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            tasas = data.get("rates", {})

            if moneda_destino.upper() in tasas:
                conversion = cantidad * tasas[moneda_destino.upper()]
                st.success(f"{cantidad} {moneda_base.upper()} = {conversion:.2f} {moneda_destino.upper()}")
            else:
                st.error("No se encontró la moneda destino.")
        else:
            st.error("Error al conectar con la API.")
    else:
        st.warning("Por favor, completa ambos campos de moneda.")

