#!/usr/bin/env python3

import requests
from datetime import datetime, UTC
import json
import sys


API_KEY = "7dd7c705265e71f916bac02cb21cff9f"
CITY = "Dronfield"
UNITS = "metric"
LANG = "en"


DAY_ICONS = {
    "clear sky": "\uf522",

    "few clouds": "\ue302", 
    "scattered clouds": "\ue302",
    "overcast clouds": "\ue312",
    "broken clouds": "\ue312",

    "light intensity drizzle": "\ue319", 
    "drizzle": "\ue319",
    "heavy intensity drizzle": "\ue319",
    "light intensity drizzle rain": "\ue319",
    "drizzle rain": "\ue319",
    "heavy intensity drizzle rain": "\ue319",
    "shower rain and drizzle": "\ue319",
    "heavy shower rain and drizzle": "\ue319",
    "shower drizzle": "\ue319",
    "shower rain": "\ue319",
    "light rain": "\ue319",
    "light intensity shower rain": "\ue319",
    "heavy intensity shower rain": "\ue308",
    "ragged shower rain": "\ue308",
    "rain": "\ue308",
    "moderate rain": "\ue308",
    "heavy intensity rain": "\ue308",
    "very heavy rain": "\ue308",
    "extreme rain": "\ue308",
    "freezing rain": "\ue308",
    "heavy intensity rain": "\ue308",

    "thunderstorm with light rain": "\ue31d",
    "thunderstorm with rain": "\ue31d",
    "thunderstorm with heavy rain": "\ue31d",
    "light thunderstorm": "\ue31d",
    "thunderstorm": "\ue31d",
    "heavy thunderstorm": "\ue31d",
    "ragged thunderstorm": "\ue31d",
    "thunderstorm with light drizzle": "\ue31d",
    "thunderstorm with drizzle": "\ue31d",
    "thunderstorm with heavy drizzle": "\ue31d",

    "light snow": "\ue31a",
    "snow": "\ue31a",
    "heavy snow": "\uf2dc",
    "light shower sleet": "\ue35e",
    "sleet": "\ue35e",
    "light shower sleet": "\ue35e",
    "shower sleet": "\uf2dc",
    "rain and snow": "\udb81\ude7f",
    "light rain and snow": "\udb81\ude7f",
    "shower snow": "\udb81\ude7f",
    "heavy shower snow": "\udb81\ude7f",

    "mist": "\ue313",
    "smoke": "\ue313",
    "haze": "\ue313",
    "sand/dust whirls": "\ue35d",
    "fog": "\ue313",
    "sand": "\ue35d",
    "dust": "\ue35d",
    "volcanic ash": "\ue35d",
    "squalls": "\ue313",
    "tornado": "\udb82\udc98"
}

NIGHT_ICONS = {
    "clear sky": "\uf4ee",
    "few clouds": "\ue32e",
    "scattered clouds": "\ue32e",
    "overcast clouds": "\ue312",
    "broken clouds": "\ue312",

    "light intensity drizzle": "\ue319", 
    "drizzle": "\ue319",
    "heavy intensity drizzle": "\ue319",
    "light intensity drizzle rain": "\ue319",
    "drizzle rain": "\ue319",
    "heavy intensity drizzle rain": "\ue319",
    "shower rain and drizzle": "\ue319",
    "heavy shower rain and drizzle": "\ue319",
    "shower drizzle": "\ue319",
    "shower rain": "\ue319",
    "light rain": "\ue319",
    "light intensity shower rain": "\ue319",
    "heavy intensity shower rain": "\ue333",
    "ragged shower rain": "\ue333",
    "rain": "\ue333",
    "moderate rain": "\ue333",
    "heavy intensity rain": "\ue333",
    "very heavy rain": "\ue333",
    "extreme rain": "\ue333",
    "freezing rain": "\ue333",
    "heavy intensity rain": "\ue333",
    

    "thunderstorm with light rain": "\ue31d",
    "thunderstorm with rain": "\ue31d",
    "thunderstorm with heavy rain": "\ue31d",
    "light thunderstorm": "\ue31d",
    "thunderstorm": "\ue31d",
    "heavy thunderstorm": "\ue31d",
    "ragged thunderstorm": "\ue31d",
    "thunderstorm with light drizzle": "\ue31d",
    "thunderstorm with drizzle": "\ue31d",
    "thunderstorm with heavy drizzle": "\ue31d",

    "light snow": "\ue31a",
    "snow": "\ue31a",
    "heavy snow": "\uf2dc",
    "light shower sleet": "\ue35e",
    "sleet": "\ue35e",
    "light shower sleet": "\ue35e",
    "shower sleet": "\uf2dc",
    "rain and snow": "\udb81\ude7f",
    "light rain and snow": "\udb81\ude7f",
    "shower snow": "\udb81\ude7f",
    "heavy shower snow": "\udb81\ude7f",

    "mist": "\ue313",
    "smoke": "\ue313",
    "haze": "\ue313",
    "sand/dust whirls": "\ue35d",
    "fog": "\ue313",
    "sand": "\ue35d",
    "dust": "\ue35d",
    "volcanic ash": "\ue35d",
    "squalls": "\ue313",
    "tornado": "\udb82\udc98"
}


try:
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={CITY}&appid={API_KEY}&units={UNITS}&lang={LANG}"
    )
    r = requests.get(url)
    r.raise_for_status()
    data = r.json()

    temp = int(data["main"]["temp"])
    feelsLike = int(data["main"]["feels_like"])
    description = data["weather"][0]["description"]
    now = datetime.now(UTC).timestamp()
    sunrise = data["sys"]["sunrise"]
    sunset = data["sys"]["sunset"]


    if sunrise <= now <= sunset:
        icon = DAY_ICONS[description]
    else:
        icon = NIGHT_ICONS[description]
    
    
    #print(f"{icon} {temp}°C")
    print(json.dumps({
        "text": f"{icon} {temp}°C",
        "tooltip": f"<b>{description.title()}</b>\n\nfeels like {feelsLike}°C"
    }))

except Exception as e:
    print("Weather N/A")
    print(e)
    sys.exit(1)
