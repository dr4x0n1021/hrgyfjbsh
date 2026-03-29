# Dr4x0n Bot - Konfiguratsiya fayli

import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Tokenlar
BOT_TOKEN_1 = os.getenv("BOT_TOKEN_1", "YOUR_BOT_TOKEN_1")  # Asosiy bot
BOT_TOKEN_2 = os.getenv("BOT_TOKEN_2", "YOUR_BOT_TOKEN_2")  # Ikkinchi bot

# Admin IDlar
ADMIN_IDS = [int(id) for id in os.getenv("ADMIN_IDS", "123456789").split(",")]
OWNER_ID = int(os.getenv("OWNER_ID", "123456789"))

# AI API
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

# Database
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DATABASE_NAME = "dr4x0n_bot"

# Kristal (Currency) Narxlari
CRYSTAL_PRICES = {
    40: 10000,      # 10,000 so'm
    100: 25000,     # 25,000 so'm
    250: 60000,     # 60,000 so'm
    500: 110000     # 110,000 so'm
}

# Xizmat Narxlari (kristalda)
SERVICE_PRICES = {
    "cybersecurity": 5,      # URL, APK, Email, Telefon tekshirish
    "advanced_tech": 20,     # IP, WHOIS, SSL, DNS, Port, Subdomen
    "information_gathering": 200,  # Information Gathering
    "ai_helper": 10,         # AI Yordamchi
    "bot_creation": 10000,   # Bot Yaratish (bir martalik)
}

# CTF Musobaqasi
CTF_MIN_PLAYERS = 5
CTF_REWARD = {
    1: 15,  # Birinchi o'rin (15 kristal)
    2: 10,  # Ikkinchi o'rin (10 kristal)
    3: 5,   # Uchinchi o'rin (5 kristal)
}

# API Integratsiyalar
VIRUSTOTAL_API = os.getenv("VIRUSTOTAL_API", "")
ABUSEIPDB_API = os.getenv("ABUSEIPDB_API", "")
SHODAN_API = os.getenv("SHODAN_API", "")

# Kanal/Guruh/Bot
SUPPORT_CHANNEL = "@dr4x0n"
MAIN_CHANNEL = os.getenv("MAIN_CHANNEL", "")
BOT_CHANNEL = os.getenv("BOT_CHANNEL", "")
YOUTUBE_URL = os.getenv("YOUTUBE_URL", "")

# Render va UptimeRobot
RENDER_URL = os.getenv("RENDER_URL", "https://dr4x0n-bot.onrender.com")
UPTIME_ROBOT_API = os.getenv("UPTIME_ROBOT_API", "")

# Boshqa sozlamalar
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
WEBHOOK_PORT = int(os.getenv("WEBHOOK_PORT", "8000"))
AI_DAILY_LIMIT = 150  # Haftalik limit (kristal)
