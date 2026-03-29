# Admin Panel - Admin funktsiyalari
from telebot import types
from database import User, Admin, Transaction, Channel
from config import ADMIN_IDS, OWNER_ID

def is_admin(user_id):
    """Foydalanuvchi admin ekanligini tekshirish"""
    return Admin.is_admin(user_id)

def is_owner(user_id):
    """Foydalanuvchi ega ekanligini tekshirish"""
    return user_id == OWNER_ID

def get_admin_keyboard():
    """Admin paneli tugmalari"""
    markup = types.InlineKeyboardMarkup()
    
    markup.add(
        types.InlineKeyboardButton("👥 Foydalanuvchilar", callback_data="admin_users"),
        types.InlineKeyboardButton("💎 Kristal Berish", callback_data="admin_give_crystals")
    )
    markup.add(
        types.InlineKeyboardButton("📊 Statistika", callback_data="admin_stats"),
        types.InlineKeyboardButton("🔐 Adminlar", callback_data="admin_manage_admins")
    )
    markup.add(
        types.InlineKeyboardButton("📢 Kanal Boshqarish", callback_data="admin_manage_channels"),
        types.InlineKeyboardButton("⚙️ Sozlamalar", callback_data="admin_settings")
    )
    markup.add(
        types.InlineKeyboardButton("← Orqaga", callback_data="main_menu")
    )
    
    return markup

def format_user_info(user_data):
    """Foydalanuvchi ma'lumotlarini formatlash"""
    text = f"""
👤 **Foydalanuvchi Ma'lumotlari:**
├ ID: `{user_data['user_id']}`
├ Username: @{user_data.get('username', 'Yo\'q')}
├ Ism: {user_data.get('first_name', 'Yo\'q')}
├ Balans: {user_data['balance']} 💎
├ Premium: {'✅' if user_data.get('is_premium') else '❌'}
├ Ban: {'✅' if user_data.get('is_banned') else '❌'}
└ Qo'shilgan: {user_data['created_at'].strftime('%Y-%m-%d %H:%M')}
"""
    return text

def format_statistics():
    """Bot statistikasini ko'rsatish"""
    users = User.get_all_users()
    admins = Admin.get_all_admins()
    
    total_users = len(users)
    premium_users = len([u for u in users if u.get('is_premium')])
    banned_users = len([u for u in users if u.get('is_banned')])
    total_balance = sum([u['balance'] for u in users])
    
    text = f"""
📊 **BOT STATISTIKASI:**
├ Jami foydalanuvchilar: {total_users}
├ Premium foydalanuvchilar: {premium_users}
├ Ban qilinganlar: {banned_users}
├ Umumiy kristal: {total_balance} 💎
├ Jami adminlar: {len(admins)}
└ Aktiv: {total_users - banned_users}
"""
    return text

def get_user_manager_keyboard():
    """Foydalanuvchi boshqarish tugmalari"""
    markup = types.InlineKeyboardMarkup()
    
    markup.add(
        types.InlineKeyboardButton("🔍 Qidirish", callback_data="search_user"),
        types.InlineKeyboardButton("📋 Ro'yxat", callback_data="list_users")
    )
    markup.add(
        types.InlineKeyboardButton("🚫 Ban", callback_data="ban_user"),
        types.InlineKeyboardButton("✅ Ban Olib Tashlash", callback_data="unban_user")
    )
    markup.add(
        types.InlineKeyboardButton("← Orqaga", callback_data="admin_panel")
    )
    
    return markup

def get_admin_manage_keyboard():
    """Admin boshqarish tugmalari"""
    markup = types.InlineKeyboardMarkup()
    
    markup.add(
        types.InlineKeyboardButton("➕ Admin Qo'shish", callback_data="add_admin"),
        types.InlineKeyboardButton("➖ Admin O'chirish", callback_data="remove_admin")
    )
    markup.add(
        types.InlineKeyboardButton("📋 Admin Ro'yxati", callback_data="list_admins")
    )
    markup.add(
        types.InlineKeyboardButton("← Orqaga", callback_data="admin_panel")
    )
    
    return markup

def get_channel_manager_keyboard():
    """Kanal boshqarish tugmalari"""
    markup = types.InlineKeyboardMarkup()
    
    markup.add(
        types.InlineKeyboardButton("➕ Kanal Qo'shish", callback_data="add_channel"),
        types.InlineKeyboardButton("➖ Kanal O'chirish", callback_data="remove_channel")
    )
    markup.add(
        types.InlineKeyboardButton("📋 Kanal Ro'yxati", callback_data="list_channels")
    )
    markup.add(
        types.InlineKeyboardButton("← Orqaga", callback_data="admin_panel")
    )
    
    return markup


def get_channel_type_keyboard():
    """Kanal turini tanlash"""
    markup = types.InlineKeyboardMarkup()
    
    markup.add(
        types.InlineKeyboardButton("📢 Kanal", callback_data="add_channel_channel"),
        types.InlineKeyboardButton("👥 Guruh", callback_data="add_channel_group")
    )
    markup.add(
        types.InlineKeyboardButton("📺 YouTube", callback_data="add_channel_youtube"),
        types.InlineKeyboardButton("🤖 Bot", callback_data="add_channel_bot")
    )
    markup.add(
        types.InlineKeyboardButton("← Orqaga", callback_data="admin_manage_channels")
    )
    
    return markup


def format_channel_list(channels):
    """Kanal/guruh ro'yxatini formatlash"""
    if not channels:
        return "📋 Kanal yoki guruh mavjud emas."

    lines = ["📋 **SAQLANGAN KANALLAR VA GURUHLAR:**"]
    for index, channel in enumerate(channels, start=1):
        channel_id = channel.get('channel_id', "Noma'lumot")
        channel_name = channel.get('name', "Noma'lumot")
        channel_type = channel.get('type', 'unknown')
        lines.append(f"{index}. `{channel_id}` — {channel_name} ({channel_type})")

    return "\n".join(lines)

# Admin harakatlari
class AdminActions:
    @staticmethod
    def give_crystals(user_id, amount, admin_id):
        """Foydalanuvchiga kristal berish"""
        User.add_balance(user_id, amount)
        Transaction.create(
            user_id,
            amount,
            "reward",
            f"Admin {admin_id} tomonidan kristal berildi"
        )
        return True

    @staticmethod
    def ban_user(user_id):
        """Foydalanuvchini blokblokir qilish"""
        from database import users_collection
        users_collection.update_one(
            {"user_id": user_id},
            {"$set": {"is_banned": True}}
        )
        return True

    @staticmethod
    def unban_user(user_id):
        """Foydalanuvchini blokadadan chiqarish"""
        from database import users_collection
        users_collection.update_one(
            {"user_id": user_id},
            {"$set": {"is_banned": False}}
        )
        return True
