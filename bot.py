import time
import requests

TOKEN = "9135989649:AAFuuuiB67lj22or-6HdldH6hAzB4_Cwde8"
CHAT_ID = "1011360488"

UPBIT_API = "https://" + "https://upbit.com"
BINANCE_API = "https://" + "https://binance.com"
TG_API = "https://" + f"api.telegram.org/bot{TOKEN}/sendMessage"

seen_ids = set()

def send_msg(text):
    try:
        requests.post(TG_API, data={"chat_id": CHAT_ID, "text": text}, timeout=5)
    except Exception:
        pass

send_msg("🚀 Kripto Listeleme Botu 7/24 Aktif! Upbit ve Binance taranıyor...")

while True:
    try:
        r_upbit = requests.get(UPBIT_API, timeout=5).json()
        for item in r_upbit.get("data", {}).get("notices", []):
            uid = f"upbit_{item['id']}"
            if uid not in seen_ids:
                if seen_ids:
                    link = "https://" + f"https://upbit.com{item['id']}"
                    send_msg(f"🚨 UPBIT YENİ DUYURU:\n{item['title']}\n{link}")
                seen_ids.add(uid)

        r_binance = requests.get(BINANCE_API, timeout=5).json()
        articles = r_binance.get("data", {}).get("catalogs", [{}])[0].get("articles", [])
        for art in articles:
            bid = f"binance_{art['id']}"
            if bid not in seen_ids:
                if seen_ids:
                    link = "https://" + f"https://binance.com{art['code']}"
                    send_msg(f"🟡 BINANCE YENİ LİSTELEME:\n{art['title']}\n{link}")
                seen_ids.add(bid)

    except Exception:
        pass
    time.sleep(3)
  
