# 🚀 QUICK START - DR4X0N BOT

## 📋 Proyektning Strukturasi

```
dr4x0n-bots/
├── main_bot.py              # Asosiy bot
├── admin_panel.py           # Admin xizmatlar
├── config.py                # Konfiguratsiya
├── database.py              # MongoDB modellar
├── api_toolkit.py           # API utilities (Security, Hash, Network, AI)
├── bot_creator.py           # Bot yaratish xizmati
├── handlers.py              # CTF va Bot handlers
├── health_check.py          # Health check server (Render)
├── keepalive.py             # UptimeRobot keep-alive
├── requirements.txt         # Python packages
├── .env.example             # Environment template
├── Dockerfile               # Docker container
├── docker-compose.yml       # Multi-container setup
├── render.yaml              # Render configuration
├── .github/workflows/       # GitHub Actions CI/CD
├── README.md                # Dokumentatsiya
├── DEPLOYMENT.md            # Deploy qo'llanmasi
├── CONTRIBUTING.md          # Hissa qo'shish
├── LICENSE                  # MIT License
└── test_bot.py              # Unit tests
```

## 🎯 Bot Funktsiyalari

| Funktsiya | Narx | API |
|-----------|------|-----|
| URL Tekshirish | 5 💎 | VirusTotal |
| APK Tekshirish | 5 💎 | VirusTotal |
| Email Tekshirish | 5 💎 | Custom |
| Telefon Tekshirish | 5 💎 | Custom |
| ID/Username Qidiruvi | 5 💎 | Telegram |
| Parol Kuchi | 5 💎 | Custom |
| Hash Generatsiya | 5 💎 | Crypto |
| **Advanced Tech** | **20 💎** | **Multiple** |
| IP Geolokatsiya | 20 💎 | IPApi/AbuseIPDB |
| WHOIS | 20 💎 | CLI |
| SSL Tekshirish | 20 💎 | OpenSSL |
| DNS Lookup | 20 💎 | nslookup |
| Port Skan | 20 💎 | Socket |
| Subdomen | 20 💎 | Custom |
| **AI Yordamchi** | **10 💎** | **Groq/OpenAI** |
| **CTF O'yini** | **Free** | **Custom** |
| **Bot Yaratish** | **10,000 💎** | **Template** |

---

## ⚙️ SETUP INSTRUCTIONS

### 1. LOKAL DEVELOPMENT (5 min)

```bash
# Clone
git clone https://github.com/dr4x0n/dr4x0n-bots.git
cd dr4x0n-bots

# Virtual env
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install
pip install -r requirements.txt

# Setup .env
cp .env.example .env
# Edit .env va BOT_TOKEN_1, MONGO_URI o'rnatish

# Run
python main_bot.py
```

### 2. MONGODB SETUP (3 min)

**Option A: Local MongoDB**
```bash
# macOS
brew install mongodb-community
brew services start mongodb-community

# Linux
sudo apt-get install -y mongodb

# Windows
# Download: https://www.mongodb.com/try/download/community
```

**Option B: MongoDB Atlas (Recommended)**
1. https://www.mongodb.com/cloud/atlas
2. Free cluster yaratish
3. Connection string: `.env` ga MONGO_URI

### 3. TELEGRAM BOT SETUP (2 min)

1. Telegram-da @BotFather oching
2. `/newbot` -> Bot nomini kiriting
3. Token oling
4. `.env` ga BOT_TOKEN_1 qo'ying

### 4. API KEYS (Optional)

```env
# Security APIs
VIRUSTOTAL_API=your_key
ABUSEIPDB_API=your_key
SHODAN_API=your_key

# AI APIs (bot xizmatlar uchun)
OPENAI_API_KEY=sk-...
GROQ_API_KEY=gsk_...
```

---

## 🌐 RENDER.COM DEPLOY (10 min)

### Step 1: Repository Setup
```bash
# Lokal git stash/clean
git clean -fd
git status

# Push GitHub-ga
git remote add origin https://github.com/YOUR_USERNAME/dr4x0n-bots.git
git branch -M main
git push -u origin main
```

### Step 2: Render Dashboard
1. https://render.com saytiga kirish
2. **New +** → **Web Service**
3. Repository: `https://github.com/YOUR_USERNAME/dr4x0n-bots`
4. **Settings:**
   - Build: `pip install -r requirements.txt`
   - Start: `python main_bot.py`
   - Plan: Free/Starter

### Step 3: Environment Variables
```
BOT_TOKEN_1=YOUR_TOKEN_HERE
BOT_TOKEN_2=YOUR_SECOND_TOKEN
MONGO_URI=mongodb+srv://user:pass@cluster.mongodb.net/
ADMIN_IDS=123456789,987654321
OWNER_ID=123456789
OPENAI_API_KEY=sk-...
GROQ_API_KEY=gsk_...
```

### Step 4: Deploy
**Render avtomatik deploy qiladi!** 
- Status: Render Dashboard → Deployments
- URL: `https://YOUR_APP_NAME.onrender.com`

---

## 🔄 UPTIME ROBOT SETUP (5 min)

1. https://uptimerobot.com
2. **New Monitor → HTTP (Ping)**
3. URL: `https://YOUR_APP.onrender.com/health`
4. Interval: 5 minutes
5. **Save** ✅

---

## 🐳 DOCKER SETUP (Ixtiyori)

```bash
# Build
docker build -t dr4x0n-bot .

# Run
docker run -e BOT_TOKEN_1=TOKEN -e MONGO_URI=URI dr4x0n-bot

# Compose
docker-compose up -d
```

---

## 👥 ADMIN SETUP

### Local Admin qo'shish
```python
from database import Admin
Admin.add_admin(user_id=123456789, admin_level="owner")
```

### Admin Funktsiyalari:
- 👥 Foydalanuvchini boshqarish
- 💎 Kristal berish
- 🚫 Ban/Unban
- 📢 Kanal boshqarish
- 📊 Statistika
- 🔐 Admin boshqarish (owner only)

---

## 🎮 BOT USAGE

### User Commands
```
/start             👋 Botni boshlash
/help              ❓ Yordam
/profile           👤 Profil
/admin             ⚙️ Admin panel (admin only)
```

### Main Features
```
🔒 Kiberxavfsizlik     → URL, APK, Email, Telefon tekshirish
🔬 Ilg'or Tech         → IP, WHOIS, SSL, DNS, Port, Subdomen
🤖 AI Yordamchi        → Kiberxavfsizlik savollari
🎮 CTF O'yini          → Musobaqalar
🤖 Bot Yaratish        → O'z botingiz yarating
💎 Kristallar          → Sotib olish
👤 Profil              → Ma'lumotlar
❓ Yordam              → Dokumentatsiya
```

---

## 💎 KRISTAL SISTEM

### Narxlar
```
40 💎 = 10,000 so'm
100 💎 = 25,000 so'm
250 💎 = 60,000 so'm
500 💎 = 110,000 so'm
```

### Harakat
- Admin kristal beradi
- Bot xizmatlaridan sotib olish
- CTF musobaqalardan ishlash

---

## 🧪 TESTING

```bash
# All tests
python test_bot.py

# Specific test
python -m unittest test_bot.TestSecurityTools

# Coverage (optional)
pip install coverage
coverage run -m unittest test_bot.py
coverage report
```

---

## 🔍 DEBUGGING

```bash
# Logs ko'rish
tail -f bot.log

# Debug mode
LOG_LEVEL=DEBUG python main_bot.py

# Database shell
mongo "mongodb+srv://user:pass@cluster.mongodb.net/"
db.users.find()
```

---

## 📞 SUPPORT

- **Xato:** GitHub Issues
- **Savol:** GitHub Discussions
- **Telegram:** @dr4x0n
- **Channel:** @dr4x0n_bots

---

## 🚀 NEXT STEPS

### ✅ Completed
- [x] Main bot setup
- [x] Admin panel
- [x] Database schema
- [x] API toolkit
- [x] Bot creation service
- [x] CTF handlers
- [x] Docker support
- [x] Render config
- [x] GitHub Actions

### 📝 TODO
- [ ] AI API integration (Groq/OpenAI)
- [ ] Advanced security APIs (full integration)
- [ ] Payment gateway (Payme, Click)
- [ ] Analytics dashboard
- [ ] Mobile app
- [ ] Bot management UI
- [ ] Multi-language support

---

## 📚 DOCUMENTATION

- 📖 [README.md](README.md) - Asosiy dokumentatsiya
- 🚀 [DEPLOYMENT.md](DEPLOYMENT.md) - Qo'llab-quvvatlash
- 🤝 [CONTRIBUTING.md](CONTRIBUTING.md) - Hissa qo'shish

---

## 🎉 READY?

### GitHub-ga push qilish:
```bash
git remote add origin https://github.com/YOUR_USERNAME/dr4x0n-bots.git
git branch -M main
git push -u origin main
```

### Render-ga deploy:
1. Render Dashboard → New Web Service
2. GitHub repository tanlash
3. Environment variables o'rnatish
4. Deploy tugmasini bosish

**That's it! Bot ishga tushadi!** 🚀

---

**❓ Savollar?** → [@dr4x0n](https://t.me/dr4x0n)
