import os
import requests
from apscheduler.schedulers.blocking import BlockingScheduler
from telegram import Bot

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

bot = Bot(token=BOT_TOKEN)
scheduler = BlockingScheduler()

def check_new_memecoins():
    try:
        response = requests.get("https://pump.fun/api/v1/coins?chain=solana")
        data = response.json()

        for coin in data.get("coins", []):
            name = coin.get("name")
            symbol = coin.get("symbol")
            address = coin.get("address")
            volume = coin.get("volume")

            if volume and volume > 1000:
                message = (
                    f"🚀 Neuer Solana Memecoin entdeckt!\n"
                    f"Name: {name}\n"
                    f"Symbol: {symbol}\n"
                    f"Volumen: {volume}\n"
                    f"Link: https://birdeye.so/token/{address}"
                )
                bot.send_message(chat_id=CHAT_ID, text=message)
                print(f"Nachricht gesendet: {name}")

    except Exception as e:
        print(f"Fehler bei API oder Telegram: {e}")

scheduler.add_job(check_new_memecoins, 'interval', seconds=60)

if __name__ == "__main__":
    print("🚀 Bot läuft... (CTRL+C zum Stoppen)")
    scheduler.start()
