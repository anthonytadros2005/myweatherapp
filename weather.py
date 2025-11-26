import requests

API_KEY = "ca8e51ffcc1a51ef11c95816e9746ea6"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def main():
    while True:
        city = input("Enter a city name: ")

        if city.upper() == "EXIT":
            print("Bye!")
            break

        request_url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(request_url)

        if response.status_code == 200:
            data = response.json()
            temp = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]
            desc = data["weather"][0]["description"]
            humidity = data["main"]["humidity"]
            wind = data["wind"]["speed"]

            print(f"\nWeather in {city}:")
            print("Temperature:", temp, "°C")
            print("Feels like:", feels_like, "°C")
            print("Description:", desc)
            print(f"Humidity   : {humidity}%")
            print(f"Wind Speed : {wind} m/s")

        elif response.status_code == 404:
            print("\nThis city doesn't exist, check your spelling")
        else:
            print("Error: could not get weather data.")
            print("Details:", response.text)

if __name__ == "__main__":
    main()
