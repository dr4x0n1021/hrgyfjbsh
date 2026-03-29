# Database modellari va funktsiyalari
from datetime import datetime
from pymongo import MongoClient
from config import MONGO_URI, DATABASE_NAME

client = MongoClient(MONGO_URI)
db = client[DATABASE_NAME]

# Koleksiyalar
users_collection = db["users"]
transactions_collection = db["transactions"]
admins_collection = db["admins"]
ctf_collection = db["ctf_games"]
bots_collection = db["user_bots"]
channels_collection = db["channels"]

# Foydalanuvchi modeli
class User:
    @staticmethod
    def create(user_id, username, first_name):
        existing = users_collection.find_one({"user_id": user_id})
        if existing:
            return existing

        user_data = {
            "user_id": user_id,
            "username": username,
            "first_name": first_name,
            "balance": 0,
            "ai_usage_today": 0,
            "created_at": datetime.now(),
            "is_banned": False,
            "is_premium": False,
            "referral_code": None,
            "referred_by": None,
            "language": None,
        }
        users_collection.insert_one(user_data)
        return user_data

    @staticmethod
    def get(user_id):
        return users_collection.find_one({"user_id": user_id})

    @staticmethod
    def set_language(user_id, language_code):
        users_collection.update_one(
            {"user_id": user_id},
            {"$set": {"language": language_code}}
        )

    @staticmethod
    def add_balance(user_id, amount):
        users_collection.update_one(
            {"user_id": user_id},
            {"$inc": {"balance": amount}}
        )

    @staticmethod
    def reduce_balance(user_id, amount):
        users_collection.update_one(
            {"user_id": user_id},
            {"$inc": {"balance": -amount}}
        )

    @staticmethod
    def get_all_users():
        return list(users_collection.find())

# Admin modeli
class Admin:
    @staticmethod
    def add_admin(user_id, admin_level="moderator"):
        admin_data = {
            "user_id": user_id,
            "admin_level": admin_level,  # owner, admin, moderator
            "created_at": datetime.now(),
            "permissions": {
                "manage_users": True,
                "give_crystals": True,
                "manage_admins": admin_level in ["owner", "admin"],
                "manage_channels": admin_level in ["owner", "admin"],
            }
        }
        admins_collection.update_one(
            {"user_id": user_id},
            {"$set": admin_data},
            upsert=True
        )
        return admin_data

    @staticmethod
    def remove_admin(user_id):
        admins_collection.delete_one({"user_id": user_id})

    @staticmethod
    def get_admin(user_id):
        return admins_collection.find_one({"user_id": user_id})

    @staticmethod
    def get_all_admins():
        return list(admins_collection.find())

    @staticmethod
    def is_admin(user_id):
        return admins_collection.find_one({"user_id": user_id}) is not None

# Tranzaksiya modeli
class Transaction:
    @staticmethod
    def create(user_id, amount, transaction_type, description=""):
        transaction_data = {
            "user_id": user_id,
            "amount": amount,
            "type": transaction_type,  # buy, reward, service_payment
            "description": description,
            "date": datetime.now(),
        }
        transactions_collection.insert_one(transaction_data)
        return transaction_data

    @staticmethod
    def get_user_transactions(user_id, limit=10):
        return list(transactions_collection.find(
            {"user_id": user_id}
        ).sort("date", -1).limit(limit))

# CTF Musobaqasi modeli
class CTFGame:
    @staticmethod
    def create_game(creator_id, group_id, questions):
        game_data = {
            "creator_id": creator_id,
            "group_id": group_id,
            "questions": questions,
            "players": [],
            "status": "waiting",  # waiting, active, finished
            "created_at": datetime.now(),
            "started_at": None,
            "finished_at": None,
            "winners": []
        }
        result = ctf_collection.insert_one(game_data)
        return str(result.inserted_id)

    @staticmethod
    def add_player(game_id, player_id):
        from bson import ObjectId
        ctf_collection.update_one(
            {"_id": ObjectId(game_id)},
            {"$push": {"players": {"id": player_id, "score": 0, "answers": []}}}
        )

    @staticmethod
    def finish_game(game_id, winners):
        from bson import ObjectId
        ctf_collection.update_one(
            {"_id": ObjectId(game_id)},
            {
                "$set": {
                    "status": "finished",
                    "finished_at": datetime.now(),
                    "winners": winners
                }
            }
        )

# Foydalanuvchi Bot modeli (bot yaratish xizmati uchun)
class UserBot:
    @staticmethod
    def create(creator_id, bot_token, bot_name):
        bot_data = {
            "creator_id": creator_id,
            "token": bot_token,
            "name": bot_name,
            "created_at": datetime.now(),
            "is_active": True,
        }
        result = bots_collection.insert_one(bot_data)
        return str(result.inserted_id)

    @staticmethod
    def get_user_bots(creator_id):
        return list(bots_collection.find({"creator_id": creator_id}))

# Kanal/Guruh modeli
class Channel:
    @staticmethod
    def add_channel(channel_id, channel_type, channel_name):
        channel_data = {
            "channel_id": channel_id,
            "type": channel_type,  # channel, group, bot, youtube
            "name": channel_name,
            "added_at": datetime.now(),
        }
        channels_collection.update_one(
            {"channel_id": channel_id},
            {"$set": channel_data},
            upsert=True
        )

    @staticmethod
    def get_all_channels():
        return list(channels_collection.find())

    @staticmethod
    def remove_channel(channel_id):
        channels_collection.delete_one({"channel_id": channel_id})
