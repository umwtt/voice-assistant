import requests

API_KEY = "cdd20ac3f267cbf697b3ad3f0891347f"  # OpenWeatherMap API anahtarını buraya ekle

def get_weather(city="Ankara"):
    """ Belirtilen şehrin hava durumu bilgisini döndürür. """
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"]
        return f"The weather in {city} is {description} with a temperature of {temp}°C."
    else:
        return "I couldn't fetch the weather data. Please check your internet connection."
