import os
import socket
import requests
from datetime import datetime
from dotenv import load_dotenv

def get_system_info():
    """
    獲取系統資訊：日期、時間、機器名稱。
    """
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    # Windows 環境下獲取機器名稱
    machine_name = os.environ.get('COMPUTERNAME') or socket.gethostname()
    
    return date_str, time_str, machine_name

def send_telegram_notification():
    """
    發送 Telegram 通知。
    """
    # 載入環境變數
    load_dotenv()
    
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')
    
    if not token or not chat_id:
        print("錯誤：請在 .env 檔案中設定 TELEGRAM_BOT_TOKEN 和 TELEGRAM_CHAT_ID。")
        return

    date_str, time_str, machine_name = get_system_info()
    
    message = (
        f"🚀 **程式執行通知**\n\n"
        f"📅 執行日期: `{date_str}`\n"
        f"⏰ 執行時間: `{time_str}`\n"
        f"💻 機器名稱: `{machine_name}`"
    )
    
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        print(f"[{time_str}] 訊息已成功發送至 Telegram。")
    except requests.exceptions.RequestException as e:
        print(f"[{time_str}] 發送失敗: {e}")

if __name__ == "__main__":
    send_telegram_notification()
