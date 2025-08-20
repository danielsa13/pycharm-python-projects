import datetime as dt
import requests
import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.geometry("300x300")
root.title("Weather App")

entercity = ttk.Entry(root)
entercity.grid(row=0, column=0)

enterbutton = ttk.Button(root, text="Enter")
enterbutton.grid(row=0, column=1)

root.mainloop()

base_url = "http://api.openweathermap.org/data/2.5/weather?"
city = "Ghana"

def kelvin_to_celsius_fahrenheit(kelvin):
    celsuis = kelvin - 273.15
    fahrenheit = celsuis * 1.8 + 32
    return celsuis, fahrenheit

# url = base_url + "appid=" + api_key + "&q=" + city
# response = requests.get(url).json()
#
# temp_kelvin = response['main']['temp']
# temp_celsuis, temp_fahrenheit = kelvin_to_celsius_fahrenheit(temp_kelvin)
# feels_like_kelvin = response['main']['feels_like']
# feels_like_celsuis, feels_like_fahrenheit = kelvin_to_celsius_fahrenheit(feels_like_kelvin)
# humidity = response['main']['humidity']
# description = response['weather'][0]['description']
# sunrise_time =dt.datetime.utcfromtimestamp(response['sys']['sunrise'] + response['timezone'])
# sunset_time =dt.datetime.utcfromtimestamp(response['sys']['sunset'] + response['timezone'])
# wind_speed = response['wind']['speed']
#
# print(f"Temperature in {city}: {temp_celsuis:.2f}°C or {temp_fahrenheit}°F")
# print(f"Temperature in {city} feels like: {feels_like_celsuis:.2f}°C or {feels_like_fahrenheit:.2f}°F")
# print(f"Humidity in {city}: {humidity}%")
# print(f"Wind speed in {city}: {wind_speed}m/s")
# print(f"Weather description in {city}: {description}")
# print(f"Sunrise time in {city}: {sunrise_time}")
# print(f"Sunset time in {city}: {sunset_time}")