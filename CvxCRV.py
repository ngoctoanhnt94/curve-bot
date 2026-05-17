
import requests
import time

# ===== TELEGRAM CONFIG =====
BOT_TOKEN = "8731666361:AAH0BYJDnqwyJxj8Nk0bH1-ACXi5LB3YJE4"
CHAT_ID = "5816184274"

# ===== DEXSCREENER API =====
URL = "https://api.dexscreener.com/latest/dex/pairs/ethereum/0x971add32Ea87f10bD192671630be3BE8A11b8623"


def send_telegram(message):
    telegram_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    requests.post(telegram_url, data=payload)

def get_ratio():
    response = requests.get(URL)
    data = response.json()

    pair = data["pair"]

    ratio = float(pair["priceNative"])
    cvxcrv_price = float(pair["priceUsd"])

    # Tính giá CRV
    crv_price = cvxcrv_price / ratio

    return ratio, cvxcrv_price, crv_price

while True:
    try:
        ratio, cvxcrv_price, crv_price = get_ratio()

        message = (
            f"📊 cvxCRV Update\n\n" f"Ratio (cvxCRV/CRV): {ratio:.4f}\n" f"cvxCRV Price: ${cvxcrv_price:.4f}\n" f"CRV Price: ${crv_price:.4f}"
        )

        send_telegram(message)

        print("Sent:", message)

    except Exception as e:
        print("Error:", e)

    # 20 phút
    time.sleep(600)
