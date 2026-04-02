import os
import sys
import time
import subprocess
import threading
from dotenv import load_dotenv
import requests
import re

def set_telegram_webhook(bot_token, webhook_url):
    url = f"https://api.telegram.org/bot{bot_token}/setWebhook"
    payload = {"url": webhook_url}
    print(f"Setting webhook for bot to {webhook_url}...")
    try:
        response = requests.post(url, json=payload, timeout=5)
        if response.status_code == 200:
            print("Success:", response.json())
        else:
            print("Failed:", response.text)
    except Exception as e:
        print(f"Error setting webhook: {e}")

def get_localhost_run_url(port):
    print("Opening tunnel via localhost.run...")
    # Spawn SSH
    process = subprocess.Popen(
        ["ssh", "-o", "StrictHostKeyChecking=no", "-R", f"80:127.0.0.1:{port}", "nokey@localhost.run"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )
    url = None
    url_pattern = re.compile(r'(https://[a-zA-Z0-9.-]+\.lhr\.life)')
    
    def consume_stdout():
        nonlocal url
        for line in iter(process.stdout.readline, ''):
            if line: print("Tunnel:", line.strip())
            if not url:
                match = url_pattern.search(line)
                if match:
                    url = match.group(1)

    t = threading.Thread(target=consume_stdout, daemon=True)
    t.start()
    
    # Wait for URL to be parsed
    for _ in range(30):
        if url: break
        time.sleep(0.5)
            
    return url, process

if __name__ == '__main__':
    # Load environment variables from .env
    load_dotenv()
    
    port = 8000
    public_url = None
    tunnel_process = None
    
    try:
        public_url, tunnel_process = get_localhost_run_url(port)
        if not public_url:
            print("Failed to get public URL from localhost.run.")
    except Exception as e:
         print(f"Error starting tunnel: {e}")

    # Set Telegram Webhook if we have a public URL
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    if public_url:
        if not bot_token:
            print("Error: TELEGRAM_BOT_TOKEN not found in .env file.")
        else:
            # We wait a moment for tunnel to settle
            webhook_endpoint = f"{public_url}/api/telegram-webhook"
            set_telegram_webhook(bot_token, webhook_endpoint)

    # Start FastAPI Server
    print(f"Starting FastAPI Server on port {port}...")
    try:
        subprocess.run([sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", str(port), "--reload"])
    except KeyboardInterrupt:
        print("Shutting down...")
    finally:
        if tunnel_process:
            tunnel_process.terminate()
