# 🚀 DEPLOYMENT VA SETUP GUIDE

## I. LOKAL DEVELOPMENT

### 1. Loyihani klonlash
```bash
git clone https://github.com/dr4x0n/dr4x0n-bots.git
cd dr4x0n-bots
```

### 2. Virtual environment
```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Dependensiyalar
```bash
pip install -r requirements.txt
```

### 4. MongoDB o'rnatish (Lokal)
```bash
# MongoDB Community Edition o'rnatish
# macOS:
brew tap mongodb/brew
brew install mongodb-community

# Linux (Ubuntu):
wget -qO - https://www.mongodb.org/static/pgp/server-6.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu $(lsb_release -cs)/mongodb-org/6.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list
sudo apt-get update
sudo apt-get install -y mongodb-org

# Start MongoDB:
sudo systemctl start mongod
```

### 5. Environment setup
```bash
cp .env.example .env

# .env faylidagi quyidagilarni to'ldiring:
# BOT_TOKEN_1 - Asosiy bot token (Telegram BotFather'dan)
# BOT_TOKEN_2 - Ikkinchi bot token
# ADMIN_IDS - Admin foydalanuvchi IDlari (vergul bilan ajratilgan)
# OWNER_ID - Ega ID
# MONGO_URI - MongoDB URI (lokal: mongodb://localhost:27017)
```

### 6. Botni ishga tushirish
```bash
python main_bot.py
```

---

## II. RENDER.COM-GA DEPLOY QILISH

### 1. GitHub reponi yaratish
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/dr4x0n/dr4x0n-bots.git
git push -u origin main
```

### 2. Render.com sozlash

#### Render akkaunt yaratish:
1. https://render.com saytiga o'ting
2. GitHub bilan login qiling
3. "New +" -> "Web Service" tanlang

#### New Web Service:
- **Repository:** `https://github.com/dr4x0n/dr4x0n-bots.git`
- **Branch:** `main`
- **Runtime:** `Python 3.11`
- **Build command:** `pip install -r requirements.txt`
- **Start command:** `python main_bot.py`
- **Plan:** Free (yoki Starter - $12/month)

#### Environment Variables o'rnatish:
1. "Add Environment Variable" qilish:

| Key | Value |
|-----|-------|
| `BOT_TOKEN_1` | Your bot token here |
| `BOT_TOKEN_2` | Your second bot token |
| `MONGO_URI` | MongoDB Atlas URI |
| `ADMIN_IDS` | 123456789,987654321 |
| `OWNER_ID` | Your ID |
| `OPENAI_API_KEY` | OpenAI API key |
| `GROQ_API_KEY` | Groq API key |

### 3. MongoDB Atlas sozlash

1. https://www.mongodb.com/cloud/atlas saytiga кирish
2. Free cluster yaratish
3. Database User yaratish (username/password)
4. IP Whitelist-ga 0.0.0.0/0 qo'shish
5. Connection String olib, `.env`-ga qo'yish:
```
mongodb+srv://username:password@cluster.mongodb.net/dr4x0n_bot?retryWrites=true&w=majority
```

### 4. Deploy qilish
```bash
git push origin main
# Render avtomatik deploy qiladi
```

---

## III. UPTIMEROBOT SOZLASH

UptimeRobot bot o'chib qolmasligi uchun:

### 1. UptimeRobot akkaunt
1. https://uptimerobot.com saytiga o'ting
2. Akkaunt yaratish va login qiling

### 2. New Monitor yaratish
- **Monitor Type:** HTTP (Ping)
- **Website URL:** `https://your-render-app.onrender.com/health`
- **Monitoring Interval:** 5 minutes
- **Alert Contacts:** Email

### 3. Render Dashboard-da background job qilish
Opsiyonal - keep-alive script:
```bash
# Background job yaratish
curl -X POST https://api.render.com/v1/services/web \
  -H "Authorization: Bearer $RENDER_API_KEY" \
  -d '{
    "type": "background_worker",
    "name": "keepalive",
    "startCommand": "python keepalive.py"
  }'
```

---

## IV. DOCKER BILAN DEPLOY

### 1. Docker o'rnatish
```bash
# macOS:
brew install docker

# Linux:
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
```

### 2. Docker image build qilish
```bash
docker build -t dr4x0n-bot:latest .
```

### 3. Docker container ishga tushirish
```bash
docker run -d \
  --name dr4x0n_bot \
  -e BOT_TOKEN_1=your_token \
  -e BOT_TOKEN_2=your_token \
  -e MONGO_URI=mongodb://mongo:27017 \
  dr4x0n-bot:latest
```

### 4. Docker Compose-da (Recommended)
```bash
# .env faylidagi sozlamalar
docker-compose up -d
```

### 5. Status tekshirish
```bash
docker ps  # Running containers
docker logs dr4x0n_bot  # Bot logs
docker exec -it dr4x0n_bot bash  # Container ichiga kirish
```

---

## V. GITHUB ACTIONS DEPLOYMENT

### 1. Secrets qo'shish (GitHub Dashboard)
- Settings -> Secrets -> New repository secret

Required secrets:
- `RENDER_SERVICE_ID` - Render service ID
- `RENDER_API_KEY` - Render API key
- `BOT_TOKEN_1` - Bot token
- `ADMIN_CHAT_ID` - Admin Telegram ID

### 2. Deploy workflow
```bash
# Push qilish:
git add .
git commit -m "Updates"
git push origin main

# GitHub Actions avtomatik deploy qiladi
# Actions tab-dan status ko'rish mumkin
```

---

## VI. TELEGRAM BOT SOZLASH

### 1. BotFather-da bot yaratish
1. Telegram-da @BotFather-ni oching
2. `/newbot` command qilish
3. Bot nomini va username kiriting
4. Token oling va `.env`-ga qo'ying

### 2. Bot komandalar
```bash
# BotFather-ga quyidagisini jo'natish:
/setcommands

start - Botni boshlash
help - Yordam
profile - Profil ma'lumotlari
admin - Admin panel
check - URL tekshirish
```

### 3. Bot izihlari
```
/setinline - Inline query yoqish
/setinlinefeedback - Inline feedback
/setjoingroups - Guruhga qo'shish
```

---

## VII. MONITORING VA DEBUGGING

### Logs ko'rish
```bash
# Render:
Logs tab-dan ko'rish

# Local:
python main_bot.py 2>&1 | tee bot.log

# Docker:
docker logs -f dr4x0n_bot
```

### Database tekshirish
```bash
# MongoDB Atlas Web Shell
# atau
mongo "mongodb+srv://user:pass@cluster.mongodb.net/dr4x0n_bot"

# Collections:
db.users.find()
db.transactions.find()
db.admins.find()
```

### Performance monitoring
```bash
# Render Analytics:
1. Render Dashboard
2. Your Service
3. "Metrics" tab

# Status:
curl https://your-app.onrender.com/health
```

---

## VIII. TROUBLESHOOTING

### Bot suhbat yo'q
```bash
# 1. Token tekshirish
echo $BOT_TOKEN_1

# 2. Bot user/password tekshirish (BotFather)
# 3. Logs ko'rish
# 4. Server status tekshirish
curl https://api.telegram.org/botTOKEN/getMe
```

### MongoDB ulanish xatosi
```bash
# Connection string tekshirish
# IP Whitelist o'rnatish (MongoDB Atlas)
# Network access - 0.0.0.0/0 yoki specific IP
```

### Render Memory yetarli bo'lmadi
```bash
# Free plan limitini ko'rish
# Paid plan-ga o'tmoq (Standart - $25/month)
# Cache bilan optimize qilish
```

### UptimeRobot ping chaqirmadi
```bash
# Health endpoint (https://your-app.onrender.com/health)
# Render service restarting
# UptimeRobot settings tekshirish
```

---

## IX. DEPLOY AFTER UPDATES

```bash
# Changes qilish
nano config.py
nano main_bot.py

# Git push qilish
git add .
git commit -m "Updates: added new feature"
git push origin main

# Render avtomatik re-deploy qiladi
# Status: Render Dashboard -> Deployments
```

---

## X. MAINTENANCE

### Regular backups
```bash
# MongoDB backup
mongodump --uri="mongodb+srv://user:pass@cluster.mongodb.net/dr4x0n_bot" --out=./backup

# Restore
mongorestore ./backup
```

### Database cleanup
```bash
# O'chirilgan foydalanuvchilarni o'chirish
db.users.deleteMany({is_banned: true})

# Old transactions o'chirish (30 kundan eski)
db.transactions.deleteMany({date: {$lt: new Date(Date.now() - 30*24*60*60*1000)}})
```

### Updates
```bash
# Package updates
pip install -U -r requirements.txt

# Git pull
git pull origin main

# Restart
git push origin main
```

---

## ✅ CHECKLIST - JOY ГОТОВО?

- [ ] GitHub repo yaratildi
- [ ] .env setup qilindi
- [ ] MongoDB Atlas yaratildi
- [ ] Bot token olingani
- [ ] Render app yaratildi
- [ ] Environment variables o'rnatildi
- [ ] Deploy successful ✅
- [ ] UptimeRobot sozlandi
- [ ] Bot ishga tushdi ✅

---

**🎉 Harammakum! Bot ready to serve!**
