import requests
import time

TOKEN = "8485935908:AAE9I81tmMcsls9H-4TUqAFCcuKr79PaTHk"
CHAT_ID = "459919511"


def get_btc_price():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": "bitcoin",
        "vs_currencies": "usd"
    }

    response = requests.get(url, params=params)
    data = response.json()

    return data["bitcoin"]["usd"]


def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    params = {
        "chat_id": CHAT_ID,
        "text": text
    }

    requests.get(url, params=params)


last_price = None

while True:
    try:
        price = get_btc_price()
        print(f"Цена сейчас: {price}")

        if last_price is not None:
            if price > last_price:
                send_message(f"🚀 BTC растет: {price}")
            elif price < last_price:
                send_message(f"📉 BTC падает: {price}")

        last_price = price

    except Exception as e:
        print("Ошибка:", e)

    time.sleep(60)