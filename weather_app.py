import requests

API_KEY = "66b9caab3a13537130e6cdd5694964cc"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code == 200:
            return data
        elif response.status_code == 404:
            print(f"City '{city}' not found. Check the spelling!")
            return None
        else:
            print(f"Error: {data.get('message', 'Something went wrong')}")
            return None

    except requests.exceptions.ConnectionError:
        print("No internet connection. Please check your network!")
        return None

def display_weather(data, city):
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"].capitalize()
    wind_speed = data["wind"]["speed"]
    country = data["sys"]["country"]

    print(f"\n{'='*40}")
    print(f"  Weather in {city.title()}, {country}")
    print(f"{'='*40}")
    print(f"  Condition   : {description}")
    print(f"  Temperature : {temp}°C (feels like {feels_like}°C)")
    print(f"  Humidity    : {humidity}%")
    print(f"  Wind Speed  : {wind_speed} m/s")
    print(f"{'='*40}\n")

def main():
    print("Welcome to the Weather App!")
    print("-" * 40)

    while True:
        city = input("\nEnter city name (or 'quit' to exit): ").strip()

        if city.lower() == "quit":
            print("Goodbye!")
            break

        if not city:
            print("Please enter a city name!")
            continue

        data = get_weather(city)

        if data:
            display_weather(data, city)

main()