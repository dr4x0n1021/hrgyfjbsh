# Keep-alive script - Render serverni ishga tushirilgan saqlash
import requests
import time
import os
from config import RENDER_URL

def keep_alive():
    """Har 5 minutda render serverini ping qilish"""
    while True:
        try:
            response = requests.get(f"{RENDER_URL}/health", timeout=10)
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Keep-alive ping: {response.status_code}")
        except Exception as e:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Keep-alive xatosi: {e}")
        
        # 5 minutdan keyin qayta ping
        time.sleep(300)

if __name__ == "__main__":
    print("🔄 Keep-alive service ishga tushmoqda...")
    keep_alive()
