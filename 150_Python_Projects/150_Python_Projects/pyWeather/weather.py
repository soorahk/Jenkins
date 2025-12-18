import requests


def fetch_weather_data(api_key, city_name):
    """Fetches weather data from the OpenWeatherMap API for the given city."""
    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    complete_url = f"{base_url}appid={api_key}&q={city_name}"

    response = requests.get(complete_url)
    data = response.json()

    return data


def display_weather_data(data):
    """Displays weather data if the city is found."""
    if data.get('cod') != '404':
        if 'main' in data and 'weather' in data and 'wind' in data and 'clouds' in data:
            main_info = data['main']
            weather_info = data['weather'][0]
            wind_info = data['wind']
            clouds_info = data['clouds']

            temperature = main_info.get('temp', 'N/A')
            pressure = main_info.get('pressure', 'N/A')
            humidity = main_info.get('humidity', 'N/A')
            weather_description = weather_info.get('description', 'N/A')
            wind_speed = wind_info.get('speed', 'N/A')
            wind_direction = wind_info.get('deg', 'N/A')
            cloudiness = clouds_info.get('all', 'N/A')

            print(f"Temperature (in Kelvin) = {temperature}")
            print(f"Atmospheric Pressure (in hPa) = {pressure}")
            print(f"Humidity (in percentage) = {humidity}")
            print(f"Wind Speed (in m/s) = {wind_speed}")
            print(f"Wind Direction (in degrees) = {wind_direction}")
            print(f"Cloudiness (in percentage) = {cloudiness}")
            print(f"Weather Description = {weather_description}")
        else:
            print("Error: Unexpected data format received from the API.")
            print("API Response:", data)
    else:
        print("City Not Found")


def main():
    """Main function to execute the weather fetching and displaying process."""
    # Enter your API key from openweathermap.org here
    api_key = 'Your_API_Key_Here'

    # Input city name here
    city_name = input('Enter city name: ')

    # Fetch weather data
    weather_data = fetch_weather_data(api_key, city_name)

    # Display weather data
    display_weather_data(weather_data)


if __name__ == "__main__":
    main()
