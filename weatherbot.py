import requests
from dotenv import load_dotenv
import os


load_dotenv()
api_key = os.getenv("OPENWEATHERAPI_KEY")


#Request User City
city_name = input(f"Kindly enter the name of your city: ")
state = input(f"Kindly enter the name of your state: ")
country = input(f"Kindly enter the name of your country: ")


#Getting Geolocation
geo = {
    "q": f"{city_name}, {state}, {country}",
    "appid": api_key,
    "limit": 1
}
response = requests.get("http://api.openweathermap.org/geo/1.0/direct", params = geo)
geolocation = response.json()
lat = geolocation[0]["lat"]
lon = geolocation[0]["lon"]


#Getting Weather System
weat = {
    "lat": lat,
    "lon": lon,
    "appid": api_key,
    "units": "metric"
}
response = requests.get("https://api.openweathermap.org/data/2.5/weather", params = weat)
weather = response.json()
print(f"📍 City: {city_name}")
print(f"🌡️ Temperature: {weather["main"]["temp"]}°C")
print(f"🌧️ Weather: {weather["weather"][0]["description"]}")
print(f"💧 Humidity: {weather["main"]["humidity"]}")
print(f"💨 Wind Speed: {weather["wind"]["speed"]}")
