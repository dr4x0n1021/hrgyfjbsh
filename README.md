# 🤖 Dr4x0n Bot - Kiberxavfsizlik va AI Sistema

Telegram bot loyihasi - kiberxavfsizlik, AI tahlil va CTF musobaqalari uchun.

## 🎯 Funktsiyalar

### 🔒 Kiberxavfsizlik Xizmatlar
- URL, APK, Email, Telefon tekshirish
- Telegram ID/Username qidiruvi
- Parol kuchi va Hash generatsiya
- **Narx:** 5 💎/so'rov

### 🔬 Ilg'or Texnologiyalar
- IP Geolokatsiya, WHOIS, SSL tekshirish
- DNS Lookup, Port Skan, Subdomen enumeration
- **Narx:** 20 💎/so'rov

### 🤖 AI Yordamchi
- Kiberxavfsizlik savollari
- Haftalik limit: 150 💎
- **Narx:** 10 💎/so'rov

### 🎮 CTF Musobaqalari
- 5+ o'yinchi uchun musobaqalar
- **Prixodlar:** 🥇 15💎, 🥈 10💎, 🥉 5💎

### 🤖 Bot Yaratish
- AI yordamida o'z botingiz yarating
- **Bir martalik:** 10,000 💎
- **Oylik:** 200 💎/bot

### 👨‍💼 Admin Panel
- Foydalanuvchilari boshqarish
- Kristal berish/olib tashlash
- Kanal/Guruh boshqarish
- Statistika va reyting

## 📦 Ishga Tushirish

### 1. Reponi klonlash
```bash
git clone https://github.com/dr4x0n/dr4x0n-bots.git
cd dr4x0n-bots
```

### 2. Virtualenv yaratish
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv\Scripts\activate  # Windows
```

### 3. Dependensiyalarni o'rnatish
```bash
pip install -r requirements.txt
```

### 4. Environment setup
```bash
cp .env.example .env
# .env faylidagi BOT_TOKEN_1, BOT_TOKEN_2 va boshqa API keylarini qo'ying
```

### 5. MongoDB sozlash
```bash
# MongoDB Atlas: https://www.mongodb.com/cloud/atlas
# MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/
```

### 6. Botni ishga tushirish
```bash
python main_bot.py
```

## 🌐 Render.com-ga Deploy Qilish

### 1. Render-da New Service yaratish
- Repository link: `https://github.com/dr4x0n/dr4x0n-bots`
- Runtime: Python 3.11
- Build command: `pip install -r requirements.txt`
- Start command: `python main_bot.py`

### 2. Environment Variables o'rnatish
```
BOT_TOKEN_1=your_token_here
BOT_TOKEN_2=your_token_here
MONGO_URI=your_mongodb_uri
ADMIN_IDS=123456789,987654321
OWNER_ID=123456789
```

### 3. Deploy qilish
```bash
git push origin main
# Render avtomatik deploy qiladi
```

## ⏰ UptimeRobot sozlash

1. [UptimeRobot](https://uptimerobot.com/) saytiga kiring
2. New Monitor yaratish:
   - URL: `https://your-render-app.onrender.com/health`
   - Check Interval: 5 minutlar
   - Alert Contacts: Email yoki SMS

```bash
# Keep-alive job ishga tushirish
python keepalive.py
```

## 🛠️ Konfiguratsiya

### `config.py` - Asosiy sozlamalar
- Bot tokenlar
- Admin IDlar
- API keylar
- Xizmat narxlari
- CTF sozlamalari

### `database.py` - MongoDB modellar
- User, Admin, Transaction
- CTF, UserBot, Channel

### `admin_panel.py` - Admin funktsiyalari
- Foydalanuvchi boshqarish
- Kristal berish
- Kanal boshqarish

### `bot_creator.py` - Bot yaratish xizmati
- Bot template generatsiya
- Guruh boshqarish
- CTF rejimi

## 📊 Database Struktura

### Users Collection
```javascript
{
  user_id: Number,
  username: String,
  first_name: String,
  balance: Number,
  is_premium: Boolean,
  is_banned: Boolean,
  created_at: Date
}
```

### Admins Collection
```javascript
{
  user_id: Number,
  admin_level: String, // "owner", "admin", "moderator"
  permissions: Object,
  created_at: Date
}
```

### Transactions Collection
```javascript
{
  user_id: Number,
  amount: Number,
  type: String, // "buy", "reward", "service_payment"
  description: String,
  date: Date
}
```

## 🔐 Xavfsizlik

- `.env` fayli `.gitignore`-ga qo'shing
- Bot tokenlarni public ne saqlang
- Admin IDlarni maxfiy saqlang
- API keylarni muhofaza qiling

## 🐛 Debugging

```bash
# Debug mode
LOG_LEVEL=DEBUG python main_bot.py

# Logs
tail -f app.log
```

## 📞 Qo'llab-quvvatlash

- **Admin Panel:** Foydalanuvchilar va kristallar
- **Yordam Kanali:** @dr4x0n
- **Bot Obuna:** @dr4x0n_bots

## 📝 Litsenziya

MIT License - [Baʼzisi shunga o'xshash]

## 🤝 Contributing

1. Fork qilish
2. Feature branch yaratish (`git checkout -b feature/AmazingFeature`)
3. Commitlar (`git commit -m 'Add some AmazingFeature'`)
4. Push qilish (`git push origin feature/AmazingFeature`)
5. Pull Request ochish

## 👨‍💻 Muallif

**Dr4x0n** - Kiberxavfsizlik va Bot Ishlanma Mutaxassisi

---

**⭐ Agar sizga yoqsa, repo'ni star beringizni so'raymiz!**

🚀 **Render-ga Deploy:** [![Deploy](https://render.com/images/deploy-to-render-button.svg)](https://dashboard.render.com/blueprint)

📚 **Dokumentatsiya:** [Wiki](https://github.com/dr4x0n/dr4x0n-bots/wiki)
