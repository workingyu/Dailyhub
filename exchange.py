import requests


def get_rates():

    url = "https://open.er-api.com/v6/latest/USD"

    data = requests.get(url).json()

    usd_jpy = data["rates"]["JPY"]
    usd_cny = data["rates"]["CNY"]

    jpy_cny = usd_cny / usd_jpy

    return {
        "USDJPY": round(usd_jpy, 6),
        "USDCNY": round(usd_cny, 6),
        "JPYCNY": round(jpy_cny, 6)
    }