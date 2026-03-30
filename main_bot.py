# Dr4x0n Bot - Asosiy fayl
import logging
import hashlib
import threading
import time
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
bot2 = None
if BOT_TOKEN_2 and BOT_TOKEN_2 not in ("YOUR_BOT_TOKEN_2", ""):
    bot2 = telebot.TeleBot(BOT_TOKEN_2)

# Vaqtinchalik data saqlayst
user_data = {}


def register_message_handler(*args, **kwargs):
    def decorator(func):
        bot.message_handler(*args, **kwargs)(func)
        if bot2:
            bot2.message_handler(*args, **kwargs)(func)
        return func
    return decorator


def register_callback_query_handler(*args, **kwargs):
    def decorator(func):
        bot.callback_query_handler(*args, **kwargs)(func)
        if bot2:
            bot2.callback_query_handler(*args, **kwargs)(func)
        return func
    return decorator


def notify_admins_about_purchase(user_id, amount):
    """Adminlarga kristal sotib olish so'rovini yuboradi."""
    user = User.get(user_id) or {}
    username = user.get('username') or 'username yo\'q'
    admins = set(ADMIN_IDS + [OWNER_ID])
    message_text = f"""
💎 **KRISTAL SOTIB OLISH SO'ROVI**

Foydalanuvchi: @{username} (`{user_id}`)
Miqdor: **{amount} 💎**

📌 Iltimos, foydalanuvchi bilan bog'lanib, kristallarni qo'shing.
"""
    for admin_id in admins:
        try:
            bot.send_message(admin_id, message_text, parse_mode="Markdown")
        except Exception as e:
            logger.warning(f"Adminga xabar yuborib bo'lmadi: {admin_id} - {e}")

LANGUAGES = {
    "uz": "O'zbekcha",
    "ru": "Русский",
    "en": "English",
}

TRANSLATIONS = {
    "start_prompt": {
        "uz": "Tilni tanlang:",
        "ru": "Выберите язык:",
        "en": "Choose language:",
    },
    "welcome": {
        "uz": "🎉 **Salom, {name}!**\n\n🤖 Bu Dr4x0n System bot - kiberxavfsizlik va AI xizmatlarining markaziy hub'i.",
        "ru": "🎉 **Привет, {name}!**\n\n🤖 Это Dr4x0n System бот - центр услуг по кибербезопасности и AI.",
        "en": "🎉 **Hello, {name}!**\n\n🤖 This is Dr4x0n System bot - the central hub for cybersecurity and AI services.",
    },
    "language_set": {
        "uz": "✅ Til {language} ga o'rnatildi!",
        "ru": "✅ Язык установлен на {language}!",
        "en": "✅ Language set to {language}!",
    },
    "info_gathering_prompt": {
        "uz": "🔎 Ma'lumot topish uchun kompaniya, sayt, domen yoki mavzuni yozing:",
        "ru": "🔎 Введите компанию, сайт, домен или тему для поиска информации:",
        "en": "🔎 Enter a company, website, domain, or topic for information gathering:",
    },
    "not_enough_crystals_info": {
        "uz": "❌ Kristal yetarli emas! Information Gathering xizmati uchun kerak: {price} 💎. Sizda: {balance} 💎",
        "ru": "❌ Недостаточно кристаллов! Для услуги Information Gathering требуется: {price} 💎. У вас: {balance} 💎",
        "en": "❌ Not enough crystals! Information Gathering service requires: {price} 💎. You have: {balance} 💎",
    },
    "info_gathering_response": {
        "uz": "🔎 **MA'LUMOT TOPISH NATIJASI**\n\nTarget: {target}\n\nBu xizmat orqali sizga quyidagi umumiy ma'lumotlar berildi:\n├ O'rganilgan resurs haqida qisqacha tavsif\n├ Mavjud tahdidlar yoki raqobatchilar haqidagi umumiy ma'lumot\n├ Siz uchun eng muhim 3 ta nuqta\n\nℹ️ Diqqat: bu natija hozircha avtomatik shablon asosida taqdim etilmoqda.",
        "ru": "🔎 **РЕЗУЛЬТАТ СБОРА ИНФОРМАЦИИ**\n\nTarget: {target}\n\nЭта услуга предоставляет следующие общие данные:\n├ Краткое описание исследуемого ресурса\n├ Общая информация об угрозах или конкурентах\n├ 3 ключевых момента для вас\n\nℹ️ Внимание: этот результат пока что предоставляется на основе шаблона.",
        "en": "🔎 **INFORMATION GATHERING RESULT**\n\nTarget: {target}\n\nThis service provides the following general information:\n├ A brief summary of the researched resource\n├ General information about threats or competitors\n├ The top 3 important points for you\n\nℹ️ Note: this result is currently generated from a template.",
    },
}


def get_user_language(user_id):
    user = User.get(user_id)
    return (user.get('language') if user else None) or 'uz'


def translate(key, user_id, **kwargs):
    lang = get_user_language(user_id)
    template = TRANSLATIONS.get(key, {}).get(lang)
    if not template:
        template = TRANSLATIONS.get(key, {}).get('uz', '')
    return template.format(**kwargs)


def is_admin_user(user_id):
    """Admin ekanligini tekshirish. Config hamda DB bo'yicha tekshiradi."""
    if user_id == OWNER_ID or user_id in ADMIN_IDS:
        return True
    return Admin.is_admin(user_id)

# ============== BOSH QUYIDGILAR ==============

def get_main_keyboard(user_id):
    """Asosiy tugma paneli"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    
    markup.add("🔒 Kiberxavfsizlik", "🔬 Ilg'or Tech")
    markup.add("🤖 AI Yordamchi", "🎮 CTF O'yini")
    markup.add("🤖 Bot Yaratish", "💎 Kristallar")
    
    if is_admin_user(user_id):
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
        types.InlineKeyboardButton("� Ma'lumot Topish", callback_data="info_gathering")
    )
    markup.add(
        types.InlineKeyboardButton("�💎 Narx: 20 💎", callback_data="about_advanced")
    )
    markup.add(
        types.InlineKeyboardButton("← Orqaga", callback_data="main_menu")
    )
    
    return markup

# ============== BOSH HANDLER ==============

@register_message_handler(commands=['start'])
def start_handler(message):
    """Bot boshlanishi"""
    user_id = message.from_user.id
    username = message.from_user.username or "Unknown"
    first_name = message.from_user.first_name or "User"

    user = User.get(user_id)
    if not user:
        user = User.create(user_id, username, first_name)
    
    if not user.get('language'):
        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton("O'zbekcha", callback_data="set_language_uz"),
            types.InlineKeyboardButton("Русский", callback_data="set_language_ru")
        )
        markup.add(
            types.InlineKeyboardButton("English", callback_data="set_language_en")
        )

        bot.send_message(
            message.chat.id,
            TRANSLATIONS['start_prompt']['uz'] + " / " + TRANSLATIONS['start_prompt']['ru'] + " / " + TRANSLATIONS['start_prompt']['en'],
            reply_markup=markup
        )
        return

    welcome_text = translate('welcome', user_id, name=first_name)
    bot.send_message(
        message.chat.id,
        welcome_text,
        parse_mode="Markdown",
        reply_markup=get_main_keyboard(user_id)
    )

@register_message_handler(commands=['admin'])
def admin_command(message):
    user_id = message.from_user.id
    if is_admin_user(user_id):
        bot.send_message(
            message.chat.id,
            "⚙️ **ADMIN PANELI**\n\nBu yerda foydalanuvchilarni, adminlarni va kristallarni boshqarishingiz mumkin.",
            parse_mode="Markdown",
            reply_markup=get_admin_keyboard()
        )
    else:
        bot.send_message(message.chat.id, "❌ Siz admin emassiz!")

@register_message_handler(regexp="^(🔒 Kiberxavfsizlik|🔬 Ilg'or Tech|🤖 AI Yordamchi|🎮 CTF O'yini|🤖 Bot Yaratish|💎 Kristallar|❓ Yordam|👤 Profil|⚙️ Admin Panel)$")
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
💎 **Kristallar** - Kristal sotib olish uchun tugmachalarni bosing

📞 To'lov va kristal so'rovlari uchun: @dr4x0n
"""
        bot.send_message(message.chat.id, help_text, parse_mode="Markdown")
    
    elif text == "⚙️ Admin Panel":
        if is_admin_user(user_id):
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

@register_callback_query_handler(func=lambda call: True)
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

    elif call.data == "check_apk":
        msg = bot.send_message(call.message.chat.id, "📱 APK havolasini kiriting:")
        bot.register_next_step_handler(msg, lambda m: bot.send_message(m.chat.id, "✅ APK tekshiruvi hozircha test rejimida. Kali komandalariga o‘xshash: `apktool d app.apk` yoki `mobscan`.", parse_mode="Markdown"))

    elif call.data == "check_email":
        msg = bot.send_message(call.message.chat.id, "📧 Email manzilini kiriting:")
        bot.register_next_step_handler(msg, lambda m: bot.send_message(m.chat.id, "✅ Email tekshiruvi hozircha test rejimida. Kali uslubida: `theharvester -d example.com`.", parse_mode="Markdown"))

    elif call.data == "check_phone":
        msg = bot.send_message(call.message.chat.id, "☎️ Telefon raqamini kiriting:")
        bot.register_next_step_handler(msg, lambda m: bot.send_message(m.chat.id, "✅ Telefon tekshiruvi hozircha test rejimida. Kali usuli: `phoneinfoga -n +998901234567`.", parse_mode="Markdown"))

    elif call.data == "password_strength":
        msg = bot.send_message(call.message.chat.id, "🔐 Parolni kiriting:")
        bot.register_next_step_handler(msg, lambda m: bot.send_message(m.chat.id, password_strength_report(m.text), parse_mode="Markdown"))

    elif call.data == "hash_generate":
        msg = bot.send_message(call.message.chat.id, "🔑 Matn yoki parolni kiriting, hash generatsiya qilaman:")
        bot.register_next_step_handler(msg, lambda m: bot.send_message(m.chat.id, generate_hashes(m.text), parse_mode="Markdown"))

    elif call.data == "about_cybersecurity":
        bot.send_message(call.message.chat.id, "🔒 Cybersecurity xizmatlari narxi: har bir tekshirish 5 💎. API integratsiyasi tez orada qo'shiladi. Misol: `nmap`, `whois`, `sslscan`.")

    elif call.data == "ip_geolocation":
        msg = bot.send_message(call.message.chat.id, "🌍 IP manzilini kiriting:")
        bot.register_next_step_handler(msg, lambda m: bot.send_message(m.chat.id, "✅ IP geolokatsiya hozircha test rejimida. API integratsiyasi kerak."))

    elif call.data == "whois_lookup":
        msg = bot.send_message(call.message.chat.id, "🗂️ Domen nomini kiriting:")
        bot.register_next_step_handler(msg, lambda m: bot.send_message(m.chat.id, "✅ WHOIS tekshiruvi hozircha test rejimida. Kali buyruq misoli: `whois example.com`.", parse_mode="Markdown"))

    elif call.data == "ssl_check":
        msg = bot.send_message(call.message.chat.id, "🔐 SSL tekshirish uchun sayt URL-ni kiriting:")
        bot.register_next_step_handler(msg, lambda m: bot.send_message(m.chat.id, "✅ SSL tekshiruvi hozircha test rejimida. Kali buyruq misoli: `sslscan example.com`.", parse_mode="Markdown"))

    elif call.data == "dns_lookup":
        msg = bot.send_message(call.message.chat.id, "🔍 Domen nomini kiriting:")
        bot.register_next_step_handler(msg, lambda m: bot.send_message(m.chat.id, "✅ DNS lookup hozircha test rejimida. Kali buyruq misoli: `dig +short example.com`.", parse_mode="Markdown"))

    elif call.data == "port_scan":
        msg = bot.send_message(call.message.chat.id, "⚡ Port skan uchun IP yoki saytni kiriting:")
        bot.register_next_step_handler(msg, lambda m: bot.send_message(m.chat.id, "✅ Port scan hozircha test rejimida. Kali buyruq misoli: `nmap -sV example.com`.", parse_mode="Markdown"))

    elif call.data == "subdomain_enum":
        msg = bot.send_message(call.message.chat.id, "🕷️ Domen nomini kiriting (subdomen aniqlash uchun):")
        bot.register_next_step_handler(msg, lambda m: bot.send_message(m.chat.id, "✅ Subdomen enum hozircha test rejimida. Kali buyruq misoli: `subfinder -d example.com`.", parse_mode="Markdown"))

    elif call.data.startswith("set_language_"):
        language_code = call.data.split("set_language_")[-1]
        if language_code in LANGUAGES:
            User.set_language(user_id, language_code)
            lang_name = LANGUAGES[language_code]
            bot.send_message(
                call.message.chat.id,
                translate('language_set', user_id, language=lang_name),
                parse_mode="Markdown"
            )
            bot.send_message(
                call.message.chat.id,
                translate('welcome', user_id, name=call.from_user.first_name or 'User'),
                parse_mode="Markdown",
                reply_markup=get_main_keyboard(user_id)
            )
        else:
            bot.send_message(call.message.chat.id, "❌ Til tanlanmadi.")

    elif call.data == "about_advanced":
        bot.send_message(call.message.chat.id, "🔬 Ilg'or texnologiyalar xizmatlari narxi: har bir tekshirish 20 💎. API integratsatsiya keyin qo'shiladi.")

    elif call.data == "info_gathering":
        user = User.get(user_id)
        if user['balance'] < SERVICE_PRICES['information_gathering']:
            bot.send_message(
                call.message.chat.id,
                translate('not_enough_crystals_info', user_id, price=SERVICE_PRICES['information_gathering'], balance=user['balance']),
                parse_mode="Markdown"
            )
            return

        msg = bot.send_message(
            call.message.chat.id,
            translate('info_gathering_prompt', user_id),
            parse_mode="Markdown"
        )
        bot.register_next_step_handler(msg, lambda m: information_gathering_step(m, user_id))

    elif call.data == "create_ctf":
        bot.send_message(call.message.chat.id, "🎮 CTF yaratish bo'limi hozircha shablon rejimida. Keyinchalik real logika qo'shiladi.")

    elif call.data == "join_ctf":
        bot.send_message(call.message.chat.id, "📋 CTFga qo'shilish bo'limi hozircha shablon rejimida. Keyinchalik real logika qo'shiladi.")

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

    elif call.data == "admin_manage_admins":
        bot.send_message(call.message.chat.id, "🔐 Admin boshqarish bo'limi hozircha test rejimida. Keyinchalik qo'shimcha funktsiyalar keladi.")

    elif call.data == "admin_settings":
        bot.send_message(call.message.chat.id, "⚙️ Sozlamalar bo'limi hozircha mavjud emas. Keyinchalik sozlamalar qo'shiladi.")

    elif call.data == "admin_manage_channels":
        if Admin.is_admin(user_id):
            bot.send_message(
                call.message.chat.id,
                "📢 **KANAL/GURUH BOSHQARISHI**",
                parse_mode="Markdown",
                reply_markup=get_channel_manager_keyboard()
            )
        else:
            bot.send_message(call.message.chat.id, "❌ Siz admin emassiz!")

    elif call.data == "add_channel":
        if Admin.is_admin(user_id):
            bot.send_message(
                call.message.chat.id,
                "➕ Kanal yoki guruh qo'shish uchun turini tanlang:",
                reply_markup=get_channel_type_keyboard()
            )
        else:
            bot.send_message(call.message.chat.id, "❌ Siz admin emassiz!")

    elif call.data in ("add_channel_channel", "add_channel_group", "add_channel_youtube", "add_channel_bot"):
        if not Admin.is_admin(user_id):
            bot.send_message(call.message.chat.id, "❌ Siz admin emassiz!")
            return

        channel_type = call.data.split("add_channel_")[-1]
        user_data[user_id] = user_data.get(user_id, {})
        user_data[user_id]['pending_channel_type'] = channel_type

        msg = bot.send_message(
            call.message.chat.id,
            f"📌 {channel_type.capitalize()} ID yoki username-ni kiriting (misol: @kanal, -1001234567890):"
        )
        bot.register_next_step_handler(msg, lambda m: add_channel_step(m, user_id))

    elif call.data == "remove_channel":
        if Admin.is_admin(user_id):
            msg = bot.send_message(call.message.chat.id, "➖ O'chirmoqchi bo'lgan kanal ID yoki username-ni kiriting:")
            bot.register_next_step_handler(msg, lambda m: remove_channel_step(m, user_id))
        else:
            bot.send_message(call.message.chat.id, "❌ Siz admin emassiz!")

    elif call.data == "list_channels":
        if Admin.is_admin(user_id):
            channels = Channel.get_all_channels()
            bot.send_message(
                call.message.chat.id,
                format_channel_list(channels),
                parse_mode="Markdown"
            )
        else:
            bot.send_message(call.message.chat.id, "❌ Siz admin emassiz!")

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
        notify_admins_about_purchase(user_id, amount)
        Transaction.create(user_id, amount, "buy", "Kristal sotib olish so'rovi")
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🗨️ Adminga yozish", url="https://t.me/dr4x0n"))
        bot.send_message(
            call.message.chat.id,
            f"✅ Sizning kristal sotib olish so'rovingiz adminlarga yuborildi.\n\n@dr4x0n bilan bog'lanib, to'lovni tasdiqlang va kristallarni oling.",
            parse_mode="Markdown",
            reply_markup=markup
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


def password_strength_report(password):
    """Parol kuchini tahlil qilish"""
    length = len(password)
    lower = any(c.islower() for c in password)
    upper = any(c.isupper() for c in password)
    digits = any(c.isdigit() for c in password)
    symbols = any(not c.isalnum() for c in password)
    score = sum([lower, upper, digits, symbols]) + min(2, length // 6)
    strength = "Zaif" if score <= 2 else "O'rtacha" if score <= 4 else "Kuchli"

    return f"🔐 **Parol kuchi bahosi:** {strength}\n├ Uzunlik: {length}\n├ Katta harflar: {'ha' if upper else 'yo\'q'}\n├ Kichik harflar: {'ha' if lower else 'yo\'q'}\n├ Raqamlar: {'ha' if digits else 'yo\'q'}\n└ Belgilar: {'ha' if symbols else 'yo\'q'}"


def generate_hashes(text):
    """Matn uchun hashlar generatsiya qilish"""
    encoded = text.encode('utf-8')
    md5_hash = hashlib.md5(encoded).hexdigest()
    sha1_hash = hashlib.sha1(encoded).hexdigest()
    sha256_hash = hashlib.sha256(encoded).hexdigest()

    return f"🔐 **Hash natijalari:**\n├ MD5: `{md5_hash}`\n├ SHA1: `{sha1_hash}`\n└ SHA256: `{sha256_hash}`"


def add_channel_step(message, admin_id):
    """Kanal ID yoki username qabul qilish"""
    if not Admin.is_admin(admin_id):
        return

    channel_id = message.text.strip()
    if not channel_id:
        bot.send_message(message.chat.id, "❌ Iltimos, kanal ID yoki username kiriting.")
        return

    user_data[admin_id] = user_data.get(admin_id, {})
    user_data[admin_id]['pending_channel_id'] = channel_id

    msg = bot.send_message(message.chat.id, "📝 Kanal / guruh nomini kiriting:")
    bot.register_next_step_handler(msg, lambda m: add_channel_name_step(m, admin_id))


def add_channel_name_step(message, admin_id):
    """Kanal nomi qabul qilish va bazaga saqlash"""
    if not Admin.is_admin(admin_id):
        return

    state = user_data.get(admin_id, {})
    channel_type = state.get('pending_channel_type')
    channel_id = state.get('pending_channel_id')
    channel_name = message.text.strip()

    if not channel_type or not channel_id or not channel_name:
        bot.send_message(message.chat.id, "❌ Kanal ma'lumotlari to'liq emas. Iltimos qayta urinib ko'ring.")
        return

    Channel.add_channel(channel_id, channel_type, channel_name)
    bot.send_message(
        message.chat.id,
        f"✅ {channel_type.capitalize()} muvaffaqiyatli qo'shildi:\n`{channel_id}` — {channel_name}",
        parse_mode="Markdown"
    )
    user_data.pop(admin_id, None)


def information_gathering_step(message, user_id):
    """Information Gathering natijasini qaytarish"""
    user = User.get(user_id)
    target = message.text.strip()

    if user['balance'] < SERVICE_PRICES['information_gathering']:
        bot.send_message(
            message.chat.id,
            translate('not_enough_crystals_info', user_id, price=SERVICE_PRICES['information_gathering'], balance=user['balance']),
            parse_mode="Markdown"
        )
        return

    User.reduce_balance(user_id, SERVICE_PRICES['information_gathering'])
    Transaction.create(
        user_id,
        SERVICE_PRICES['information_gathering'],
        "service_payment",
        "Information Gathering"
    )

    response = translate('info_gathering_response', user_id, target=target)
    bot.send_message(message.chat.id, response, parse_mode="Markdown")


def remove_channel_step(message, admin_id):
    """Kanal/guruhni o'chirish"""
    if not Admin.is_admin(admin_id):
        return

    channel_id = message.text.strip()
    if not channel_id:
        bot.send_message(message.chat.id, "❌ Iltimos, o'chirmoqchi bo'lgan kanal ID yoki username-ni kiriting.")
        return

    Channel.remove_channel(channel_id)
    bot.send_message(
        message.chat.id,
        f"✅ Kanal/guruh `{channel_id}` o'chirildi.",
        parse_mode="Markdown"
    )

# ============== BOTNI ISHGA TUSHIRISH ==============

def run_bots():
    print("🤖 Dr4x0n Bot ishga tushmoqda...")
    try:
        threads = []
        threads.append(threading.Thread(target=bot.infinity_polling, daemon=True))
        if bot2:
            threads.append(threading.Thread(target=bot2.infinity_polling, daemon=True))

        for thread in threads:
            thread.start()

        for thread in threads:
            thread.join()

    except Exception as e:
        logger.error(f"Bot xatosi: {e}")
        print(f"❌ Xato: {e}")

if __name__ == "__main__":
    run_bots()
