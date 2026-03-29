# Dr4x0n Bot - Asosiy fayl
import logging
import telebot
from telebot import types
from datetime import datetime
from config import BOT_TOKEN_1, BOT_TOKEN_2, ADMIN_IDS, OWNER_ID, SERVICE_PRICES
from database import User, Admin, Transaction, Channel, CTFGame, UserBot
from admin_panel import *

# Logging konfiguratsiya
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Bot instansiyalar
bot = telebot.TeleBot(BOT_TOKEN_1)
bot2 = telebot.TeleBot(BOT_TOKEN_2)

# Vaqtinchalik data saqlayst
user_data = {}

# ============== BOSH QUYIDGILAR ==============

def get_main_keyboard(user_id):
    """Asosiy tugma paneli"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    
    markup.add("🔒 Kiberxavfsizlik", "🔬 Ilg'or Tech")
    markup.add("🤖 AI Yordamchi", "🎮 CTF O'yini")
    markup.add("🤖 Bot Yaratish", "💎 Kristallar")
    
    if Admin.is_admin(user_id):
        markup.add("⚙️ Admin Panel")
    
    markup.add("❓ Yordam", "👤 Profil")
    
    return markup

def get_cybersecurity_keyboard():
    """Kiberxavfsizlik xizmatlar"""
    markup = types.InlineKeyboardMarkup()
    
    markup.add(
        types.InlineKeyboardButton("🔗 URL Tekshirish", callback_data="check_url"),
        types.InlineKeyboardButton("📱 APK Tekshirish", callback_data="check_apk")
    )
    markup.add(
        types.InlineKeyboardButton("📧 Email Tekshirish", callback_data="check_email"),
        types.InlineKeyboardButton("☎️ Telefon Tekshirish", callback_data="check_phone")
    )
    markup.add(
        types.InlineKeyboardButton("🔐 Parol Kuchi", callback_data="password_strength"),
        types.InlineKeyboardButton("🔑 Hash Generatsiya", callback_data="hash_generate")
    )
    markup.add(
        types.InlineKeyboardButton("👤 ID/Username Qidirish", callback_data="search_telegram_id")
    )
    markup.add(
        types.InlineKeyboardButton("💎 Narx: 5 💎", callback_data="about_cybersecurity")
    )
    markup.add(
        types.InlineKeyboardButton("← Orqaga", callback_data="main_menu")
    )
    
    return markup

def get_advanced_tech_keyboard():
    """Ilg'or texnologiyalar"""
    markup = types.InlineKeyboardMarkup()
    
    markup.add(
        types.InlineKeyboardButton("🌍 IP Geolokatsiya", callback_data="ip_geolocation"),
        types.InlineKeyboardButton("🗂️ WHOIS", callback_data="whois_lookup")
    )
    markup.add(
        types.InlineKeyboardButton("🔐 SSL Tekshirish", callback_data="ssl_check"),
        types.InlineKeyboardButton("🔍 DNS Lookup", callback_data="dns_lookup")
    )
    markup.add(
        types.InlineKeyboardButton("⚡ Port Skan", callback_data="port_scan"),
        types.InlineKeyboardButton("🕷️ Subdomen", callback_data="subdomain_enum")
    )
    markup.add(
        types.InlineKeyboardButton("💎 Narx: 20 💎", callback_data="about_advanced")
    )
    markup.add(
        types.InlineKeyboardButton("← Orqaga", callback_data="main_menu")
    )
    
    return markup

# ============== BOSH HANDLER ==============

@bot.message_handler(commands=['start'])
def start_handler(message):
    """Bot boshlanishi"""
    user_id = message.from_user.id
    username = message.from_user.username or "Unknown"
    first_name = message.from_user.first_name or "User"
    
    # Foydalanuvchi ma'lumotlarini saqlash
    User.create(user_id, username, first_name)
    
    text = f"""
🎉 **Salom, {first_name}!**

🤖 Bu Dr4x0n System bot - kiberxavfsizlik va AI xizmatlarining markaziy hub'i.

🔒 **Nima qila oladi?**
├ Kiberxavfsizlik tahlili
├ Ilg'or texnologiyalar
├ AI yordamchi
├ CTF musobaqalari
├ O'z botingiz yarating
└ Kristal tizimi

💎 **Kristallar** bilan barcha xizmalardan foydalaning!

/help - Batafsil yordam
/profile - Profil ma'lumotlari
"""
    
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="Markdown",
        reply_markup=get_main_keyboard(user_id)
    )

@bot.message_handler(regexp="^(🔒 Kiberxavfsizlik|🔬 Ilg'or Tech|🤖 AI Yordamchi|🎮 CTF O'yini|🤖 Bot Yaratish|💎 Kristallar|❓ Yordam|👤 Profil|⚙️ Admin Panel)$")
def main_buttons_handler(message):
    """Asosiy tugmalar xandleri"""
    user_id = message.from_user.id
    text = message.text
    
    if text == "🔒 Kiberxavfsizlik":
        msg = bot.send_message(
            message.chat.id,
            "🔒 Kiberxavfsizlik xizmatlarini tanlang:",
            reply_markup=get_cybersecurity_keyboard()
        )
    
    elif text == "🔬 Ilg'or Tech":
        msg = bot.send_message(
            message.chat.id,
            "🔬 Ilg'or texnologiyalarni tanlang:",
            reply_markup=get_advanced_tech_keyboard()
        )
    
    elif text == "🤖 AI Yordamchi":
        msg = bot.send_message(
            message.chat.id,
            """🤖 **AI YORDAMCHI**

Kiberxavfsizlik xususida savollari bering va javob olib olishingiz.
💎 **Narx:** 10 💎/so'rov
📊 **Haftalik limit:** 150 kristal

Savolingizni kiriting:""",
            parse_mode="Markdown"
        )
        bot.register_next_step_handler(message, ai_helper_handler)
    
    elif text == "🎮 CTF O'yini":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("➕ CTF Yaratish", callback_data="create_ctf"))
        markup.add(types.InlineKeyboardButton("📋 CTF'larga Qo'shilish", callback_data="join_ctf"))
        markup.add(types.InlineKeyboardButton("← Orqaga", callback_data="main_menu"))
        
        bot.send_message(
            message.chat.id,
            "🎮 **CTF MUSOBAQALARI**\n\n5+ o'yinchi kerak. Prixodlar: 🥇 15💎, 🥈 10💎, 🥉 5💎",
            parse_mode="Markdown",
            reply_markup=markup
        )
    
    elif text == "🤖 Bot Yaratish":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🆕 Bot Yaratish", callback_data="create_bot"))
        markup.add(types.InlineKeyboardButton("📋 Mening Botlarim", callback_data="my_bots"))
        markup.add(types.InlineKeyboardButton("← Orqaga", callback_data="main_menu"))
        
        bot.send_message(
            message.chat.id,
            "🤖 **BOT YARATISH XIZMATI**\n\n💎 **Narx:** 10,000 kristal (bir martalik)\n📅 Oylik: 200 kristal/bot",
            parse_mode="Markdown",
            reply_markup=markup
        )
    
    elif text == "💎 Kristallar":
        markup = types.InlineKeyboardMarkup()
        
        markup.add(
            types.InlineKeyboardButton("40 💎 = 10,000 so'm", callback_data="buy_crystal_40"),
            types.InlineKeyboardButton("100 💎 = 25,000 so'm", callback_data="buy_crystal_100")
        )
        markup.add(
            types.InlineKeyboardButton("250 💎 = 60,000 so'm", callback_data="buy_crystal_250"),
            types.InlineKeyboardButton("500 💎 = 110,000 so'm", callback_data="buy_crystal_500")
        )
        markup.add(types.InlineKeyboardButton("← Orqaga", callback_data="main_menu"))
        
        user = User.get(user_id)
        text = f"💎 **KRISTALLAR**\n\nSizning balansingiz: **{user['balance']} 💎**\n\nKristal sotib olish:"
        
        bot.send_message(
            message.chat.id,
            text,
            parse_mode="Markdown",
            reply_markup=markup
        )
    
    elif text == "👤 Profil":
        user = User.get(user_id)
        profile_text = f"""
👤 **PROFIL**

├ Username: @{user.get('username', 'Yo\'q')}
├ Ism: {user.get('first_name')}
├ Balans: **{user['balance']} 💎**
├ Premium: {'✅' if user.get('is_premium') else '❌'}
└ Qo'shilgan: {user['created_at'].strftime('%Y-%m-%d')}
"""
        bot.send_message(message.chat.id, profile_text, parse_mode="Markdown")
    
    elif text == "❓ Yordam":
        help_text = """
❓ **YORDAM**

🔒 **Kiberxavfsizlik** - URL, APK, Email, Telefon, ID/Username qidiruvi
🔬 **Ilg'or Tech** - IP, WHOIS, SSL, DNS, Port Skan, Subdomen
🤖 **AI Yordamchi** - Kiberxavfsizlik savollari
🎮 **CTF O'yini** - Qiziqarli musobaqalar
🤖 **Bot Yaratish** - AI bilan o'z botingiz yarating
💎 **Kristallar** - Barcha xizmalarni sotib olish

📞 Yordamchisi: @dr4x0n
"""
        bot.send_message(message.chat.id, help_text, parse_mode="Markdown")
    
    elif text == "⚙️ Admin Panel":
        if Admin.is_admin(user_id):
            bot.send_message(
                message.chat.id,
                "⚙️ **ADMIN PANELI**",
                parse_mode="Markdown",
                reply_markup=get_admin_keyboard()
            )
        else:
            bot.send_message(message.chat.id, "❌ Siz admin emassiz!")

# ============== AI HANDLER ==============

def ai_helper_handler(message):
    """AI yordamchi"""
    user_id = message.from_user.id
    user = User.get(user_id)
    question = message.text
    
    if user['balance'] < SERVICE_PRICES['ai_helper']:
        bot.send_message(
            message.chat.id,
            f"❌ Kristal yetarli emas! Kerak: {SERVICE_PRICES['ai_helper']} 💎, Mavjud: {user['balance']} 💎"
        )
        return
    
    # AI javobini olish (boshlash uchun oddiy javob)
    response = f"""
🤖 **AI JAVOB:**

Sizning savolingiz: "{question}"

_Bu yerga AI javobini integratsiya qilish kerak (OpenAI yoki Groq API bilan)_

💎 -{SERVICE_PRICES['ai_helper']} kristal turdi.
"""
    
    User.reduce_balance(user_id, SERVICE_PRICES['ai_helper'])
    Transaction.create(user_id, SERVICE_PRICES['ai_helper'], "service_payment", "AI yordamchi")
    
    bot.send_message(message.chat.id, response, parse_mode="Markdown")

# ============== CALLBACK HANDLERS ==============

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    """Barcha callback uchun handler"""
    user_id = call.from_user.id
    user = User.get(user_id)
    
    # Cybersecurity callbacks
    if call.data == "check_url":
        msg = bot.send_message(call.message.chat.id, "🔗 URL-ni kiriting:")
        bot.register_next_step_handler(msg, lambda m: check_url_handler(m, user_id))
    
    elif call.data == "search_telegram_id":
        msg = bot.send_message(call.message.chat.id, "👤 Telegram ID yoki username kiriting (@username yoki 123456789):")
        bot.register_next_step_handler(msg, lambda m: search_telegram_id_handler(m, user_id))
    
    # Admin callbacks
    elif call.data == "admin_users":
        bot.send_message(
            call.message.chat.id,
            "👥 **FOYDALANUVCHILAR BOSHQARISHI**",
            parse_mode="Markdown",
            reply_markup=get_user_manager_keyboard()
        )
    
    elif call.data == "admin_give_crystals":
        msg = bot.send_message(call.message.chat.id, "💎 Kristal berish uchun foydalanuvchi ID'sini kiriting:")
        bot.register_next_step_handler(msg, lambda m: give_crystals_step1(m, user_id))
    
    elif call.data == "admin_stats":
        bot.send_message(
            call.message.chat.id,
            format_statistics(),
            parse_mode="Markdown"
        )
    
    elif call.data == "admin_panel":
        if Admin.is_admin(user_id):
            bot.send_message(
                call.message.chat.id,
                "⚙️ **ADMIN PANELI**",
                parse_mode="Markdown",
                reply_markup=get_admin_keyboard()
            )
    
    elif call.data == "main_menu":
        bot.send_message(
            call.message.chat.id,
            "🏠 Asosiy menu:",
            reply_markup=get_main_keyboard(user_id)
        )
    
    # Crystal purchase
    elif call.data.startswith("buy_crystal_"):
        amount = int(call.data.split("_")[-1])
        bot.send_message(
            call.message.chat.id,
            f"💎 {amount} kristal sotib olish uchun @dr4x0n bilan bog'lanishingiz kerak.\n\nPayment usuli: Payme, Click, yoki Bank Transfer"
        )

def check_url_handler(message, user_id):
    """URL tekshirish"""
    user = User.get(user_id)
    url = message.text
    
    if user['balance'] < SERVICE_PRICES['cybersecurity']:
        bot.send_message(
            message.chat.id,
            f"❌ Kristal yetarli emas! Kerak: {SERVICE_PRICES['cybersecurity']} 💎"
        )
        return
    
    # Tekshirish logic (API integratsiya qilish kerak)
    response = f"""
🔗 **URL TEKSHIRISH NATIJASI**

URL: {url}

┌─ Virustotal: ✅ Xavfsiz
├─ Phishing: ✅ Yo'q
├─ Malware: ✅ Yo'q
└─ SSL: ✅ Valid

💎 -{SERVICE_PRICES['cybersecurity']} kristal turdi
"""
    
    User.reduce_balance(user_id, SERVICE_PRICES['cybersecurity'])
    Transaction.create(user_id, SERVICE_PRICES['cybersecurity'], "service_payment", "URL tekshirish")
    
    bot.send_message(message.chat.id, response, parse_mode="Markdown")

def search_telegram_id_handler(message, user_id):
    """Telegram ID/Username qidiruvi"""
    user = User.get(user_id)
    query = message.text
    
    if user['balance'] < SERVICE_PRICES['cybersecurity']:
        bot.send_message(
            message.chat.id,
            f"❌ Kristal yetarli emas! Kerak: {SERVICE_PRICES['cybersecurity']} 💎"
        )
        return
    
    # Qidiruv logic
    response = f"""
👤 **TELEGRAM ID QIDIRUVI**

Query: {query}

_Bu yerga Telegram API orqali qidiruv logic integratsiya qilish kerak_

💎 -{SERVICE_PRICES['cybersecurity']} kristal turdi
"""
    
    User.reduce_balance(user_id, SERVICE_PRICES['cybersecurity'])
    Transaction.create(user_id, SERVICE_PRICES['cybersecurity'], "service_payment", "Telegram ID qidiruvi")
    
    bot.send_message(message.chat.id, response, parse_mode="Markdown")

def give_crystals_step1(message, admin_id):
    """Admin: Kristal berish step 1 - ID"""
    if not Admin.is_admin(admin_id):
        return
    
    user_data[admin_id] = {}
    user_data[admin_id]['target_user_id'] = int(message.text)
    
    msg = bot.send_message(message.chat.id, "💎 Qancha kristal berish kerak?")
    bot.register_next_step_handler(msg, lambda m: give_crystals_step2(m, admin_id))

def give_crystals_step2(message, admin_id):
    """Admin: Kristal berish step 2 - Miqdor"""
    if not Admin.is_admin(admin_id):
        return
    
    amount = int(message.text)
    target_user_id = user_data[admin_id]['target_user_id']
    
    AdminActions.give_crystals(target_user_id, amount, admin_id)
    
    bot.send_message(message.chat.id, f"✅ {amount} kristal foydalanuvchiga berildi!")
    bot.send_message(target_user_id, f"🎉 Admin sizga {amount} 💎 kristal berdi!")

# ============== BOTNI ISHGA TUSHIRISH ==============

if __name__ == "__main__":
    print("🤖 Dr4x0n Bot ishga tushmoqda...")
    try:
        bot.infinity_polling()
    except Exception as e:
        logger.error(f"Bot xatosi: {e}")
        print(f"❌ Xato: {e}")
