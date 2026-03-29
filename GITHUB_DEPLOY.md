# 📤 GITHUB-GA PUSH QILISH VA DEPLOY QILISH

## 🔑 SSH KEY SETUP (Agar kerak bo'lsa)

```bash
# SSH key yaratish
ssh-keygen -t ed25519 -C "your_email@example.com"

# SSH-agent-ni boshlash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Kalit ko'rsatish (GitHub-ga qo'shish)
cat ~/.ssh/id_ed25519.pub
```

## 📤 GITHUB-GA PUSH QILISH

### Step 1: GitHub-da repository yaratish
1. https://github.com/new saytiga o'ting
2. **Repository name:** `dr4x0n-bots`
3. **Description:** "Telegram bot - Kiberxavfsizlik va AI xizmatlar"
4. ✅ "Create repository"

### Step 2: Lokal repositorysini GitHub-ga bog'lash

```bash
cd /home/dr4x0n/Documents/Web_dr4x0n_tg

# Remote qo'shish
git remote set-url origin https://github.com/YOUR_USERNAME/dr4x0n-bots.git
# yoki SSH:
# git remote set-url origin git@github.com:YOUR_USERNAME/dr4x0n-bots.git

# Check remote
git remote -v

# Push qilish
git branch -M main
git push -u origin main
```

### Step 3: HTTPS authentication (agar SSH yo'q bo'lsa)

```bash
# Personal Access Token yaratish
# GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
# Scope: repo, workflow

git config --global credential.helper store
# First push uchun token'ni password sifatida enter qiling
```

---

## 🌐 RENDER.COM-GA DEPLOY QILISH

### Step 1: Render akkaunt
1. https://dashboard.render.com
2. GitHub bilan sign up/login

### Step 2: New Web Service

1. **Dashboard** → **New +** → **Web Service**
2. **Connect a repository:**
   - "Connect account" (GitHub)
   - Repository: `https://github.com/YOUR_USERNAME/dr4x0n-bots`
   - Branch: `main`
   - ✅ "Continue"

### Step 3: Configuration

```
Service Name:               dr4x0n-bot
Environment:                Python 3
Build Command:              pip install -r requirements.txt
Start Command:              python main_bot.py
Plan:                       Free (or Starter)
```

### Step 4: Environment Variables

**Add Environment Variables:**

```
BOT_TOKEN_1                 = YOUR_BOT_TOKEN_1
BOT_TOKEN_2                 = YOUR_BOT_TOKEN_2
MONGO_URI                   = mongodb+srv://username:password@cluster.mongodb.net/dr4x0n_bot
ADMIN_IDS                   = 123456789,987654321
OWNER_ID                    = YOUR_ID
OPENAI_API_KEY              = sk-xxxxx (ixtiyori)
GROQ_API_KEY                = gsk-xxxxx (ixtiyori)
VIRUSTOTAL_API              = your_key (ixtiyori)
ABUSEIPDB_API               = your_key (ixtiyori)
LOG_LEVEL                   = INFO
```

### Step 5: Deploy

✅ **"Create Web Service"** tugmasini bosing

**Render avtomatik:**
- Repository klonlash
- Dependencies o'rnatish
- Bot ishga tushirish
- Live URL berish

---

## ✅ Deploy Status Tekshirish

```bash
# Terminal-da
curl https://YOUR_APP_NAME.onrender.com/health

# Response:
# {"status": "ok", "message": "Dr4x0n Bot ishga tushgan"}
```

---

## 🔄 UPDATES VA RE-DEPLOYMENT

### Local chang qilish va push qilish:

```bash
# Changes qilish
nano config.py
# yoki
code main_bot.py

# Git add/commit/push
git add .
git commit -m "feat: add new feature"
git push origin main
```

**Render avtomatik:**
- GitHub webhook qabul qiladi
- Re-build boshlash
- Auto-deploy

### Status ko'rish:
1. Render Dashboard → Your Service
2. "Deployments" tab
3. Latest deployment status

---

## 🧹 TROUBLESHOOTING

### Build failed
```
1. Logs ko'rish: Render Dashboard → Logs
2. requirements.txt tekshirish
3. Python version 3.11?
4. Render redeploy qilish
```

### Bot offline
```
1. Health check URL: https://app.onrender.com/health
2. Environment variables tekshirish
3. Bot token valid?
4. Restart service: Render Dashboard → "Manual Deploy"
```

### Connection timeout
```
1. MongoDB Atlas - IP whitelist
2. 0.0.0.0/0 yoki specific IP qo'shish
3. Network access - "Allow Access from Anywhere"
```

---

## 📊 MONITORING

### Render Metrics:
- CPU usage
- Memory usage
- Requests/sec
- Response time

### Bot Logs:
```bash
# Real-time logs
Render Dashboard → Logs → Toggle "Stream" (live)

# Local logs (Docker)
docker logs -f dr4x0n-bot
```

---

## 🔐 SECURITY CHECKLIST

- [ ] `.env` va `.env.example` farqi tekshirildi
- [ ] Token va API keys public bo'lmadi
- [ ] `.gitignore` yagona
- [ ] SSH key secure
- [ ] MongoDB password strong
- [ ] Admin IDs private
- [ ] IP whitelist limited (opsiyona)

---

## 💻 CLI COMMANDS

```bash
# Git status
git status

# Last commits
git log --oneline -5

# Push
git push origin main

# Pull (updates)
git pull origin main

# Branch
git branch -a
git checkout -b feature/name
git push origin feature/name

# Merge (PR dan keyin)
git checkout main
git merge feature/name
git push origin main
```

---

## 🚀 FULL DEPLOYMENT FLOW

```
┌─────────────────────────────────────┐
│ 1. Local Repository (git)           │
│    - config.py                      │
│    - main_bot.py                    │
│    - requirements.txt               │
│    - .env (SECRET - not pushed)     │
└────────────┬────────────────────────┘
             │ git push
             ▼
┌─────────────────────────────────────┐
│ 2. GitHub Repository                │
│    - dr4x0n-bots                    │
│    - All files (except .env)        │
└────────────┬────────────────────────┘
             │ GitHub webhook
             ▼
┌─────────────────────────────────────┐
│ 3. Render Dashboard                 │
│    - Clone repo                     │
│    - Install requirements           │
│    - Load environment variables     │
│    - Start bot                      │
└────────────┬────────────────────────┘
             │ Health check
             ▼
┌─────────────────────────────────────┐
│ 4. Live Bot!                        │
│    - URL: https://...onrender.com   │
│    - Telegram: @dr4x0n_bot          │
│ ✅ READY TO SERVE!                  │
└─────────────────────────────────────┘
```

---

## 🎯 FINAL CHECKLIST

- [x] Code yozildi
- [x] `.env.example` yaratildi
- [x] requirements.txt to'ldirildi
- [x] Repository local-ga set up
- [x] GitHub-ga push qilindi
- [ ] GitHub Repository yaratildi
- [ ] Remote URL o'rnatildi
- [ ] Render akkaunt yaratildi
- [ ] Render Web Service yaratildi
- [ ] Environment variables o'rnatildi
- [ ] Deploy tugmasini bosildi
- [ ] Health check URL tekshirildi
- [x] UptimeRobot setup qilindi
- [x] Bot ishga tushdi ✅

---

**🎉 Harammakum! Deploy tayyorlangan!**

Qo'shimcha savol uchun: [@dr4x0n](https://t.me/dr4x0n)
