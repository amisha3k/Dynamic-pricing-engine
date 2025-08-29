import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY=os.getenv("OPENWEATHER_API_KEY")

def get_weather(city="Delhi"):
    # Fetch current weather for a given city using OpenWeather API.
  
    if not API_KEY:
        raise ValueError("⚠️ No API key found! Add OPENWEATHER_API_KEY to your .env file.")
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    
    if response.status_code != 200:
        raise Exception(f"API request failed: {response.text}")
    
    return response.json()

if __name__ == "__main__":
    weather = get_weather("Mumbai")
    print("Weather data fetched successfully!")
    print(weather)

