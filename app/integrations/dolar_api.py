import requests
from app.cache.redis_client import redis_client

CACHE_KEY = "usd_brl_rate"
CACHE_TTL = 600

def get_usd_brl_rate():
    cached = redis_client.get(CACHE_KEY)
    if cached:
        return float(cached)
    try:
        response = requests.get(
            "https://economia.awesomeapi.com.br/json/last/USD-BRL"
        )
        data = response.json()
        rate = float(data["USDBRL"]["bid"])
    except Exception:
        response = requests.get(
            "https://api.frankfurter.app/latest?from=USD&to=BRL"
        )
        data = response.json()
        rate = float(data["rates"]["BRL"])
    redis_client.setex(CACHE_KEY, CACHE_TTL, rate)

    return rate

def brl_to_usd(valor_brl):
    rate = get_usd_brl_rate()
    return valor_brl / rate