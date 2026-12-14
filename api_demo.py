import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/todos/1")
#print(response.status_code)

data = response.json()
#print(type(data))
#print(data["title"])

params = {
    "latitude": 51.5,
    "longitude": -0.12,
    "current": "temperature_2m,wind_speed_10m",
}
response = httpx.get(
    "https://api.open-meteo.com/v1/forecast", params=params, timeout=10
)
data = response.json()
#print(data)
#print(data["current"]["temperature_2m"])

def fetch_json(url, params=None):
    try:
        response = httpx.get(url, params=params, timeout=10)
        response.raise_for_status()
    except httpx.HTTPStatusError as e:
        print("Server returned an error:", e.response.status_code)
        return None
    except httpx.RequestError as e:
        print("Network problem:", e)
        return None
    return response.json()

#print(fetch_json("https://jsonplaceholder.typicode.com/todos/1"))
#print(fetch_json("https://jsonplaceholder.typicode.com/todos/99999"))
#print(fetch_json("https://no-such-host-xyz.invalid/"))