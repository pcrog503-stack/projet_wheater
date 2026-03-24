import streamlit as st
import requests as rq

API_KEY = st.secrets["API_KEY"]
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = rq.get(BASE_URL, params=params)
    data = response.json()

    if response.status_code != 200:
        st.error(f"❌ {data.get('message', 'Unknown error')}")
        return

    temp = data["main"]["temp"]
    wind = data["wind"]["speed"]
    desc = data["weather"][0]["description"]

    st.success(f"🌡️ {temp}°C | 💨 {wind} m/s | {desc.capitalize()}")

st.title("🌤️ Weather Checker")
city = st.text_input("Enter a city name")

if city:
    get_weather(city)
