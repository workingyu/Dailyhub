import requests

WEATHER_MAP = {
    "Sunny": "晴",
    "Clear": "大晴",
    "Partly cloudy": "多云",
    "Cloudy": "阴",
    "Overcast": "大阴",
    "Light rain": "小雨",
    "Moderate rain": "中雨",
    "Heavy rain": "大雨",
    "Light snow": "小雪",
}

def get_weather():

    data = requests.get(
        "https://wttr.in/Tokyo?format=j1",
        timeout=5
    ).json()

    current = data["current_condition"][0]

    temp = current["temp_C"]

    desc = current["weatherDesc"][0]["value"]

    desc_cn = WEATHER_MAP.get(
        desc,
        desc
    )

    return {
        "temp": str(temp),
        "desc": str(desc_cn)
    }