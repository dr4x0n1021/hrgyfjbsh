# CTF va Bot Creation Handlers
import logging
from telebot import types
from datetime import datetime
from database import User, CTFGame, UserBot, Admin
from config import CTF_MIN_PLAYERS, CTF_REWARD, SERVICE_PRICES
from bot_creator import BotCreatorService, BotGroupManager

logger = logging.getLogger(__name__)

class CTFGameHandler:
    """CTF musobaqalari uchun xanlderi"""
    
    @staticmethod
    def create_game_keyboard():
        """CTF yaratish"""
        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton("❓ Savollar Qo'shish", callback_data="ctf_add_q"),
            types.InlineKeyboardButton("⏱️ Vaqt O'rnatish", callback_data="ctf_set_time")
        )
        markup.add(
            types.InlineKeyboardButton("🎮 Boshlash", callback_data="ctf_start_game"),
            types.InlineKeyboardButton("← Orqaga", callback_data="main_menu")
        )
        return markup
    
    @staticmethod
    def format_ctf_info(game_data):
        """CTF ma'lumotlarini formatlash"""
        text = f"""
🎮 **CTF MUSOBAQASI**

├ Status: {game_data.get('status', 'unknown')}
├ O'yinchilar: {len(game_data.get('players', []))} / {CTF_MIN_PLAYERS}
├ Yaratilgan: {game_data['created_at'].strftime('%Y-%m-%d %H:%M')}
└ Prixodlar: 🥇 {CTF_REWARD[1]}💎 | 🥈 {CTF_REWARD[2]}💎 | 🥉 {CTF_REWARD[3]}💎
"""
        return text

class BotCreationHandler:
    """Bot yaratish xizmati uchun xanlderi"""
    
    @staticmethod
    def get_bot_template():
        """Bot shablonini tayyorlash"""
        template = '''
# {bot_name} - Avtomatik Yaratilgan Bot
import telebot
import logging
from telebot import types

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BOT_TOKEN = "{token}"
ADMIN_ID = {admin_id}

bot = telebot.TeleBot(BOT_TOKEN)

# ===== ASOSIY KOMANDALAR =====

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🏠 Bosh menyu", "❓ Yordam")
    bot.send_message(
        message.chat.id,
        f"👋 Salom, {message.from_user.first_name}!\\n\\n🤖 {bot_name} bot-ga xush kelibsiz!",
        reply_markup=markup
    )

@bot.message_handler(commands=['help'])
def help(message):
    text = """
📋 **BOT KOMANDALAR:**
/start - Botni boshlash
/help - Bu tavsif
/info - Bot ma'lumotlari
/admin - Admin panel (faqat admin)
"""
    bot.send_message(message.chat.id, text, parse_mode="Markdown")

@bot.message_handler(commands=['admin'])
def admin_panel(message):
    if message.from_user.id != ADMIN_ID:
        bot.send_message(message.chat.id, "❌ Siz admin emassiz!")
        return
    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("📊 Statistika", callback_data="stats"))
    markup.add(types.InlineKeyboardButton("📢 Xabar Jo'natish", callback_data="send_message"))
    
    bot.send_message(message.chat.id, "⚙️ **ADMIN PANELI**", reply_markup=markup, parse_mode="Markdown")

# ===== TUGMA XANDLERI =====

@bot.message_handler(regexp="^(🏠 Bosh menyu|❓ Yordam)$")
def buttons_handler(message):
    if message.text == "🏠 Bosh menyu":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("🔒 Xizmat 1", "🔬 Xizmat 2")
        bot.send_message(message.chat.id, "Asosiy menu:", reply_markup=markup)
    elif message.text == "❓ Yordam":
        bot.send_message(message.chat.id, "📞 Yordam uchun @admin bilan bog'lanin")

# ===== CALLBACK XANDLERI =====

@bot.callback_query_handler(func=lambda call: call.data == "stats")
def show_stats(call):
    text = """
📊 **STATISTIKA:**
├ Jami foydalanuvchilar: N/A
├ Aktiv: N/A
└ Mesajlar: N/A
"""
    bot.send_message(call.message.chat.id, text, parse_mode="Markdown")

# ===== BOT ISHGA TUSHIRISH =====

if __name__ == "__main__":
    print(f"🤖 {bot_name} bot ishga tushmoqda...")
    try:
        bot.infinity_polling()
    except Exception as e:
        logger.error(f"Bot xatosi: {{e}}")
'''
        return template
    
    @staticmethod
    def create_bot_package(bot_name, bot_token, admin_id, features=[]):
        """Bot package yaratish"""
        
        # Main bot code
        main_code = BotCreationHandler.get_bot_template().format(
            bot_name=bot_name,
            token=bot_token,
            admin_id=admin_id
        )
        
        # Config file
        config_code = f'''
# {bot_name} - Konfiguratsiya
BOT_TOKEN = "{bot_token}"
ADMIN_ID = {admin_id}
BOT_NAME = "{bot_name}"
LOG_LEVEL = "INFO"
'''
        
        # Requirements
        requirements = """pyTelegramBotAPI==4.14.0
python-dotenv==1.0.0
requests==2.31.0
"""
        
        # README
        readme = f'''# 🤖 {bot_name}

{bot_name} - Telegram bot, Dr4x0n System tomonidan AI yordamida yaratilgan.

## 🚀 Ishga tushirish

```bash
pip install -r requirements.txt
python main.py
```

## 📝 Konfiguratsiya

`.env` faylidagi `BOT_TOKEN` o'rnatish kerak.

## 📞 Qo'llab-quvvatlash

Admin: @dr4x0n

---
**Created with Dr4x0n System** ✨
'''
        
        return {
            "main.py": main_code,
            "config.py": config_code,
            "requirements.txt": requirements,
            "README.md": readme
        }

# Handlers functions
def create_bot_callback_handler(bot, call, user_id):
    """Bot yaratish callback xandleri"""
    
    if call.data == "create_bot":
        msg = bot.send_message(
            call.message.chat.id,
            "🤖 **BOT YARATISH**\n\nBot nomi kiriting:"
        )
        bot.register_next_step_handler(msg, lambda m: bot_name_step(bot, m, user_id))
    
    elif call.data == "my_bots":
        user_bots = UserBot.get_user_bots(user_id)
        if not user_bots:
            bot.send_message(call.message.chat.id, "❌ Sizda bot yo'q! Yangi bot yarating.")
            return
        
        text = "📋 **MENING BOTLARIM:**\n\n"
        for idx, user_bot in enumerate(user_bots, 1):
            status = "✅" if user_bot.get('is_active') else "❌"
            text += f"{idx}. {status} {user_bot['name']}\n"
        
        bot.send_message(call.message.chat.id, text, parse_mode="Markdown")

def bot_name_step(bot, message, user_id):
    """Bot nomi qabul qilish"""
    user = User.get(user_id)
    
    if user['balance'] < SERVICE_PRICES['bot_creation']:
        bot.send_message(
            message.chat.id,
            f"❌ Kristal yetarli emas! Kerak: {SERVICE_PRICES['bot_creation']} 💎\nMavjud: {user['balance']} 💎"
        )
        return
    
    bot_name = message.text
    
    # Bot token so'rash
    msg = bot.send_message(
        message.chat.id,
        f"✅ Bot nomi: {bot_name}\n\nEslash: @BotFather-dan bot yaratib token oling.\n\nBot token kiriting:"
    )
    
    from main_bot import user_data
    user_data[user_id] = {"bot_name": bot_name}
    bot.register_next_step_handler(msg, lambda m: bot_token_step(bot, m, user_id))

def bot_token_step(bot, message, user_id):
    """Bot token qabul qilish"""
    user_data = {}
    user = User.get(user_id)
    
    bot_token = message.text
    bot_name = user_data.get(user_id, {}).get("bot_name", "MyBot")
    
    # Token validligi
    is_valid, bot_username = BotCreatorService.validate_token(bot_token)
    
    if not is_valid:
        bot.send_message(message.chat.id, f"❌ Token noto'g'ri: {bot_username}")
        return
    
    # Bot saqlash
    UserBot.create(user_id, bot_token, bot_name)
    
    # Kristal olib tashlash
    User.reduce_balance(user_id, SERVICE_PRICES['bot_creation'])
    
    # Bot package yaratish
    bot_files = BotCreationHandler.create_bot_package(
        bot_name,
        bot_token,
        user_id
    )
    
    response_text = f"""
✅ **BOT MUVAFFAQIYATLI YARATILDI!**

🤖 Bot: {bot_name}
📝 Username: @{bot_username}
💎 -{SERVICE_PRICES['bot_creation']} kristal turdi

📝 **Bot fayllarini GitHub-ga upload qiling:**

1. `main.py` - Asosiy bot kodi
2. `config.py` - Konfiguratsiya
3. `requirements.txt` - Dependensiyalar
4. `README.md` - Dokumentatsiya

🚀 **Render.com-ga deploy:**
- Repository yangi repositoriy yarating
- Render-da qo'shish
- Environment-da BOT_TOKEN o'rnatish
- Deploy!

📚 Maslahat: Bot kodni o'z istalganingiz bo'yicha tahrirlashingiz mumkin.

❓ Yordam uchun: @dr4x0n
"""
    
    bot.send_message(message.chat.id, response_text, parse_mode="Markdown")

def create_ctf_game(bot, call, user_id):
    """CTF musobaqasi yaratish"""
    
    msg = bot.send_message(
        call.message.chat.id,
        """🎮 **CTF YARATISH**

CTF musobaqasi parameterlarini o'rnatish:

1️⃣ Guruh ID (o'tkazib yuborishingiz mumkin)
2️⃣ Savollar soni
3️⃣ Vaqt (minutlar)

Boshlash uchun "Davom etish" tugmasini bosing:"""
    )
    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("▶️ Davom etish", callback_data="ctf_setup_start"))
    
    bot.send_message(call.message.chat.id, "Tayyor?", reply_markup=markup)

def join_ctf_game(bot, call, user_id):
    """CTF-ga qo'shilish"""
    
    text = """
📋 **OYINCHILAR uchun CTF'LAR:**

Qo'shilish uchun gruppada obuuna bo'lishingiz kerak.

/getctf - Ochiq CTF musobaqalarini ko'rish
/joinctf [ID] - CTF-ga qo'shilish

🏆 **Prixodlar:**
🥇 1-o'rin: 15 💎
🥈 2-o'rin: 10 💎
🥉 3-o'rin: 5 💎
"""
    
    bot.send_message(call.message.chat.id, text, parse_mode="Markdown")
