import requests

API_KEY = "ab3989fcc18130a9a3a62146b1eb442f"

def get_data(place, forecast_days=None, kind=None):
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}"
    response = requests.get(url)
    content = response.json()
    return content

if __name__ == "__main__":
    print(get_data(place="Tokyo"))