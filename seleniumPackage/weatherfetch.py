import pandas as pd
import requests

def extract_top_cities(url):
    tables = pd.read_html(url, header=0)
    for table in tables:
        if 'City' in table.columns:
            return table.head(51)
    return None  # Return None if no suitable table is found

def fetch_weather_data(cities_df, api_key):
    weather_url = "http://api.openweathermap.org/data/2.5/weather"
    weather_data = []

    for _, row in cities_df.iterrows():  # Ensure only one iteration over each row
        city_name = row['City'].split('[')[0].strip()
        # Optionally add the state if it's available and necessary
        params = {
            'q': f"{city_name}, US",
            'appid': api_key,
            'units': 'imperial'
        }
        request_url = f"{weather_url}?q={city_name}, US&appid={api_key}&units=imperial"
        print(f"Request URL: {request_url}")  # To see the full URL being requested
        response = requests.get(request_url, params=params)

        if response.status_code == 200:
            data = response.json()
            weather_data.append({
                'City': city_name,
                'Temperature (F)': data['main']['temp'],
                'Weather': data['weather'][0]['main'],
                'Description': data['weather'][0]['description'],
                'Latitude': data['coord']['lat'],
                'Longitude': data['coord']['lon']
            })
        else:
             print(f"Failed to retrieve weather data for {city_name}. Status: {response.status_code}")

    return pd.DataFrame(weather_data)

# Main part of the script
url = 'https://en.wikipedia.org/wiki/List_of_United_States_cities_by_population'
api_key = '057db00c953003629921b34142621829'  # Ensure this is your actual OpenWeather API key

# Extract and fetch data
top_50_cities = extract_top_cities(url)
if top_50_cities is not None:
    weather_df = fetch_weather_data(top_50_cities, api_key)
    print(weather_df)
else:
    print("No city data was extracted.")
