from api_demo import fetch_json

def get_temperature(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m",
    }

    data = fetch_json("https://api.open-meteo.com/v1/forecast", params=params)
    if data is None:
        return None
    else:
       return data["current"]["temperature_2m"]
    
    
temp = get_temperature(24.7, 46.7)
if temp is None:
    print("Could not get the temperature")
else:
    print(f"Temperature: {temp}")    
    