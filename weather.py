import requests

city = input("Enter city name for weather informationf\n")

URL = "http://api.weatherapi.com/v1/current.json?key=4a6c11948bf74cc1b2a140653252010&q=" + city +"&aqi=no"
response = requests.get(URL)
weather_json = response.json()

location = weather_json.get("location").get("name")
temp = weather_json.get("current").get("temp_c")
description = weather_json.get("current").get("condition").get("text")

print("Today's weather in", location, "is", description, "and", temp, "degrees")
