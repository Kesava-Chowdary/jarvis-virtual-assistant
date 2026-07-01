import requests
from config import WEATHER_API
def get_weather(city):
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={WEATHER_API}"
        f"&units=metric"
    )
    try:
        response = requests.get(url)
        data = response.json()
        if response.status_code == 200:
            temperature = data["main"]["temp"]
            description = data["weather"][0]["description"]
            return temperature,description
        else :
            print("Weather Error:",data.get("message"))
            return None,None
    except Exception as e:
        print("Exception:",e)
        return None,None