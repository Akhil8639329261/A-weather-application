import requests

def get_weather(city, api_key):
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric'  # Use Celsius
    }
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()  # Raise error for bad status codes
        data = response.json()
        
        # Extract relevant data
        city_name = data['name']
        country = data['sys']['country']
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        description = data['weather'][0]['description'].capitalize()
        wind_speed = data['wind']['speed']
        
        # Formatted output
        print(f"\nWeather in {city_name}, {country}:")
        print(f"- Temperature: {temp}°C")
        print(f"- Humidity: {humidity}%")
        print(f"- Description: {description}")
        print(f"- Wind Speed: {wind_speed} m/s")
        
    except requests.exceptions.HTTPError as e:
        if response.status_code == 404:
            print("City not found. Please check the spelling.")
        else:
            print(f"API error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    api_key = 'YOUR_API_KEY'  # Replace with your actual API key
    city = input("Enter city name: ").strip()
    if city:
        get_weather(city, api_key)
    else:
        print("Please enter a valid city name.")
