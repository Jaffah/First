import requests

api_key = 'e36c112d88ba37ddcc332e1a61b2b33a'
city = input("Enter the city name for weather:").lower()
base_url = "http://api.openweathermap.org/data/2.5/weather?"
params = {
    "q": city,
    "appid": api_key,
    "units": "metric"
}
response = requests.get(base_url, params=params)
data = response.json()
print(data)