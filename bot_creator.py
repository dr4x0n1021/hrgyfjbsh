# Bot Creator - Foydalanuvchilar uchun bot yaratish xizmati
import telebot
from telebot import types
import logging

logger = logging.getLogger(__name__)

class BotCreatorService:
    """Foydalanuvchilarga bot yaratish xizmati"""
    
    @staticmethod
    def validate_token(token):
        """Bot tokenni tekshirish"""
        try:
            test_bot = telebot.TeleBot(token)
            me = test_bot.get_me()
            return True, me.username
        except Exception as e:
            return False, str(e)
    
    @staticmethod
    def get_bot_setup_keyboard():
        """Bot konfiguratsiya tugmalari"""
        markup = types.InlineKeyboardMarkup()
        
        markup.add(
            types.InlineKeyboardButton("📝 Bot Nomi", callback_data="setup_name"),
            types.InlineKeyboardButton("🤖 Bot Token", callback_data="setup_token")
        )
        markup.add(
            types.InlineKeyboardButton("⚙️ Opsiyalar", callback_data="setup_options"),
            types.InlineKeyboardButton("🔐 Admin", callback_data="setup_admin")
        )
        markup.add(
            types.InlineKeyboardButton("💾 Saqlash", callback_data="save_bot_config")
        )
        markup.add(
            types.InlineKeyboardButton("← Orqaga", callback_data="main_menu")
        )
        
        return markup
    
    @staticmethod
    def get_bot_features_keyboard():
        """Bot funktsiyalarini tanlash"""
        markup = types.InlineKeyboardMarkup()
        
        markup.add(
            types.InlineKeyboardButton("✅ URL Tekshirish", callback_data="feature_url_check"),
            types.InlineKeyboardButton("✅ Email Tekshirish", callback_data="feature_email_check")
        )
        markup.add(
            types.InlineKeyboardButton("✅ Admin Info", callback_data="feature_admin_info"),
            types.InlineKeyboardButton("✅ Telegram Search", callback_data="feature_tg_search")
        )
        markup.add(
            types.InlineKeyboardButton("✅ Analytics", callback_data="feature_analytics"),
            types.InlineKeyboardButton("✅ Bot Stats", callback_data="feature_stats")
        )
        markup.add(
            types.InlineKeyboardButton("✅ Sudo Code", callback_data="feature_sudo")
        )
        markup.add(
            types.InlineKeyboardButton("💾 Tayyor", callback_data="done_features")
        )
        
        return markup
    
    @staticmethod
    def create_bot_code(bot_name, token, admin_ids, features):
        """Bot uchun asosiy code yaratish"""
        
        features_code = ""
        
        if "url_check" in features:
            features_code += """
@bot.message_handler(commands=['check'])
def check_url(message):
    msg = bot.send_message(message.chat.id, '🔗 URL kiriting:')
    bot.register_next_step_handler(msg, process_url)

def process_url(message):
    url = message.text
    bot.send_message(message.chat.id, f'✅ URL tekshirildi: {url}')
"""
        
        if "admin_info" in features:
            features_code += """
@bot.message_handler(commands=['admin'])
def admin_info(message):
    markup = types.InlineKeyboardMarkup()
    for admin_id in ADMIN_IDS:
        markup.add(types.InlineKeyboardButton(f'Admin: {admin_id}', callback_data=f'admin_{admin_id}'))
    bot.send_message(message.chat.id, '👨‍💼 Adminlar:', reply_markup=markup)
"""
        
        code = f'''# {bot_name} - Avtomatik yaratilgan bot
import telebot
from telebot import types

# Konfiguratsiya
BOT_TOKEN = "{token}"
ADMIN_IDS = {admin_ids}

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start_handler(message):
    msg = "👋 Salom! {bot_name} botga welcome."
    bot.send_message(message.chat.id, msg)

@bot.message_handler(commands=['help'])
def help_handler(message):
    msg = """📋 YORDAM
/start - Boshlash
/admin - Admin ma'lumotlari
/check - URL tekshirish
"""
    bot.send_message(message.chat.id, msg)

{features_code}

if __name__ == "__main__":
    print("🤖 {{}} bot ishga tushmoqda...".format("{bot_name}"))
    bot.infinity_polling()
'''
        return code

class BotGroupManager:
    """Botni guruhga qo'shish va boshqarish"""
    
    @staticmethod
    def get_group_settings_keyboard():
        """Guruh sozlamalari"""
        markup = types.InlineKeyboardMarkup()
        
        markup.add(
            types.InlineKeyboardButton("👥 Guruhga Qo'shish", callback_data="add_to_group"),
            types.InlineKeyboardButton("📛 Nom O'zgartirish", callback_data="change_group_name")
        )
        markup.add(
            types.InlineKeyboardButton("🔐 CTF Rejimi", callback_data="ctf_mode_enable"),
            types.InlineKeyboardButton("📊 Stats", callback_data="group_stats")
        )
        markup.add(
            types.InlineKeyboardButton("← Orqaga", callback_data="main_menu")
        )
        
        return markup
    
    @staticmethod
    def get_ctf_mode_keyboard():
        """CTF rejimi sozlamalari"""
        markup = types.InlineKeyboardMarkup()
        
        markup.add(
            types.InlineKeyboardButton("➕ Savollar Qo'shish", callback_data="ctf_add_questions"),
            types.InlineKeyboardButton("⏱️ Vaqt O'rnatish", callback_data="ctf_set_time")
        )
        markup.add(
            types.InlineKeyboardButton("👥 O'yinchilar", callback_data="ctf_players"),
            types.InlineKeyboardButton("🏆 Reyting", callback_data="ctf_leaderboard")
        )
        markup.add(
            types.InlineKeyboardButton("▶️ Boshlash", callback_data="ctf_start"),
            types.InlineKeyboardButton("🔚 Tugatish", callback_data="ctf_finish")
        )
        markup.add(
            types.InlineKeyboardButton("← Orqaga", callback_data="main_menu")
        )
        
        return markup
