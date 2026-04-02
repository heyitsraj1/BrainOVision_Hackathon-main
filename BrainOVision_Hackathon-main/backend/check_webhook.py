import os
import requests
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("TELEGRAM_BOT_TOKEN")
if not token:
    print("NO TOKEN")
else:
    r = requests.get(f'https://api.telegram.org/bot{token}/getWebhookInfo')
    print(r.json())
