import requests
from langchain_ollama import ChatOllama

# Load Ollama model
llm = ChatOllama(model="llama3.2")


def get_coordinates(city):
    """
    Convert city name to latitude & longitude
    """
    url = (
        f"https://geocoding-api.open-meteo.com/v1/search"
        f"?name={city}&count=1"
    )

    response = requests.get(url)

    data = response.json()

    if "results" not in data:
        return None


    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]

    return latitude, longitude


def get_weather(lat, lon):
    """
    Get live weather from Open-Meteo
    """

    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}"
        f"&longitude={lon}"
        "&current=temperature_2m,"
        "relative_humidity_2m,"
        "wind_speed_10m"
    )

    response = requests.get(url)

    return response.json()


def explain_weather(city, weather_data):

    current = weather_data["current"]

    temperature = current["temperature_2m"]
    humidity = current["relative_humidity_2m"]
    wind = current["wind_speed_10m"]

    prompt = f"""
    You are a helpful weather assistant.

    City: {city}

    Current Weather:
    Temperature: {temperature}°C
    Humidity: {humidity}%
    Wind Speed: {wind} km/h

    Explain the weather in simple language.
    Also give clothing suggestions.
    """

    response = llm.invoke(prompt)

    return response.content


def main():

    print("\n🌤️ Weather Agent")
    print("-" * 40)

    city = input("Enter city name: ")

    coords = get_coordinates(city)

    if not coords:
        print("City not found.")
        return

    lat, lon = coords

    weather = get_weather(lat, lon)

    print("\nFetching weather...\n")

    result = explain_weather(city, weather)

    print(result)


if __name__ == "__main__":
    main()