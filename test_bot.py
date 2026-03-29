# Tests - Dr4x0n Bot Testing

import unittest
from unittest.mock import Mock, patch
from config import SERVICE_PRICES, CTF_REWARD
from database import User, Admin, Transaction
from api_toolkit import SecurityTools, HashTools, NetworkTools

class TestSecurityTools(unittest.TestCase):
    """Kiberxavfsizlik vositalarini test etish"""
    
    def test_email_validation(self):
        """Email validligi"""
        result = SecurityTools.check_email_validity("test@example.com")
        self.assertEqual(result["status"], "valid")
        
        result = SecurityTools.check_email_validity("invalid.email")
        self.assertEqual(result["status"], "invalid")
    
    def test_phone_validation(self):
        """Telefon validligi"""
        result = SecurityTools.check_phone_validity("+998901234567")
        self.assertEqual(result["status"], "valid")
        
        result = SecurityTools.check_phone_validity("123")
        self.assertEqual(result["status"], "invalid")

class TestHashTools(unittest.TestCase):
    """Hash vositalarini test etish"""
    
    def test_md5_hash(self):
        """MD5 hash"""
        hash_result = HashTools.generate_md5("test")
        self.assertEqual(hash_result, "098f6bcd4621d373cade4e832627b4f6")
    
    def test_sha256_hash(self):
        """SHA256 hash"""
        hash_result = HashTools.generate_sha256("test")
        self.assertIsNotNone(hash_result)
        self.assertEqual(len(hash_result), 64)
    
    def test_password_strength(self):
        """Parol kuchi"""
        result = HashTools.check_password_strength("Test1234!")
        self.assertEqual(result["score"], "5/5")
        
        result = HashTools.check_password_strength("weak")
        self.assertIn("3/5", result["score"])

class TestConfigValues(unittest.TestCase):
    """Konfiguratsiya qiymatlarini test etish"""
    
    def test_service_prices(self):
        """Xizmat narxlari"""
        self.assertEqual(SERVICE_PRICES["cybersecurity"], 5)
        self.assertEqual(SERVICE_PRICES["advanced_tech"], 20)
        self.assertEqual(SERVICE_PRICES["ai_helper"], 10)
    
    def test_ctf_rewards(self):
        """CTF prixodlar"""
        self.assertEqual(CTF_REWARD[1], 15)
        self.assertEqual(CTF_REWARD[2], 10)
        self.assertEqual(CTF_REWARD[3], 5)

class TestDatabaseOperations(unittest.TestCase):
    """Database operatsiyalarini test etish"""
    
    @patch('database.users_collection')
    def test_user_creation(self, mock_collection):
        """Foydalanuvchi yaratish"""
        mock_collection.update_one = Mock()
        
        User.create(123456, "testuser", "Test")
        
        mock_collection.update_one.assert_called_once()
    
    @patch('database.admins_collection')
    def test_admin_check(self, mock_collection):
        """Admin tekshirish"""
        mock_collection.find_one = Mock(return_value={"user_id": 123})
        
        result = Admin.is_admin(123)
        
        self.assertTrue(result)

if __name__ == "__main__":
    unittest.main()
