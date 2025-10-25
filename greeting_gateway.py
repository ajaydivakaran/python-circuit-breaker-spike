import requests


def fetch_greeting() -> str:
    res = requests.get('http://localhost:8080/greeting')
    return res.json()["message"]