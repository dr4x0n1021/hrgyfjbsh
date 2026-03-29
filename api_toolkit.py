# Cybersecurity APIs va Utilities

import requests
import hashlib
import string
import secrets
from config import (
    VIRUSTOTAL_API,
    ABUSEIPDB_API,
    SHODAN_API,
    OPENAI_API_KEY,
    GROQ_API_KEY
)

class SecurityTools:
    """Kiberxavfsizlik aralashtirilgan vositalar"""
    
    @staticmethod
    def check_url_virustotal(url):
        """VirusTotal-da URL tekshirish"""
        try:
            headers = {"x-apikey": VIRUSTOTAL_API}
            files = {"file": ("file", url)}
            
            response = requests.post(
                "https://www.virustotal.com/api/v3/urls",
                headers=headers,
                data={"url": url},
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "status": "success",
                    "malicious": data.get("data", {}).get("attributes", {}).get("last_analysis_stats", {}).get("malicious", 0),
                    "safe": data.get("data", {}).get("attributes", {}).get("last_analysis_stats", {}).get("undetected", 0)
                }
            return {"status": "error", "message": "VirusTotal API xatosi"}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    @staticmethod
    def check_ip_abuseipdb(ip):
        """AbuseIPDB-da IP tekshirish"""
        try:
            headers = {
                "Key": ABUSEIPDB_API,
                "Accept": "application/json"
            }
            params = {
                "ipAddress": ip,
                "maxAgeInDays": 90
            }
            
            response = requests.get(
                "https://api.abuseipdb.com/api/v2/check",
                headers=headers,
                params=params,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                abuse_data = data.get("data", {})
                return {
                    "status": "success",
                    "ip": abuse_data.get("ipAddress"),
                    "abuse_score": abuse_data.get("abuseConfidenceScore"),
                    "is_whitelisted": abuse_data.get("isWhitelisted"),
                    "reports": abuse_data.get("totalReports")
                }
            return {"status": "error", "message": "AbuseIPDB API xatosi"}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    @staticmethod
    def check_email_validity(email):
        """Email validligi tekshirish"""
        import re
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if re.match(email_pattern, email):
            return {
                "status": "valid",
                "email": email,
                "message": "Email formatı to'g'ri"
            }
        return {
            "status": "invalid",
            "email": email,
            "message": "Email formatı noto'g'ri"
        }
    
    @staticmethod
    def check_phone_validity(phone):
        """Telefon raqamini tekshirish"""
        import re
        # Uzbek format: +998XXXXXXXXX yoki 998XXXXXXXXX
        phone_pattern = r'^\+?998\d{9}$'
        
        phone_clean = phone.replace("+", "").replace("-", "").replace(" ", "")
        
        if re.match(phone_pattern, phone_clean):
            operator = {
                "90": "Beeline",
                "91": "Beeline",
                "92": "Beeline",
                "93": "Beeline",
                "94": "Beeline",
                "95": "Beeline",
                "50": "Uzavtosanoat",
                "55": "Ucell",
                "66": "Ucell",
                "77": "Ucell",
                "88": "Ucell",
                "97": "Uzavtosanoat",
                "98": "Uzavtosanoat",
                "99": "Uzavtosanoat",
                "33": "Ucell",
            }
            op_code = phone_clean[3:5]
            operator_name = operator.get(op_code, "Noma'lum")
            
            return {
                "status": "valid",
                "phone": phone_clean,
                "operator": operator_name
            }
        return {
            "status": "invalid",
            "phone": phone,
            "message": "Telefon raqami noto'g'ri"
        }

class HashTools:
    """Hash va shifrlash aralashtirilgan vositalar"""
    
    @staticmethod
    def generate_md5(text):
        """MD5 hash yaratish"""
        return hashlib.md5(text.encode()).hexdigest()
    
    @staticmethod
    def generate_sha1(text):
        """SHA1 hash yaratish"""
        return hashlib.sha1(text.encode()).hexdigest()
    
    @staticmethod
    def generate_sha256(text):
        """SHA256 hash yaratish"""
        return hashlib.sha256(text.encode()).hexdigest()
    
    @staticmethod
    def check_password_strength(password):
        """Parol kuchini tekshirish"""
        score = 0
        feedback = []
        
        if len(password) >= 8:
            score += 1
        else:
            feedback.append("❌ Minimal 8 ta belgi")
        
        if any(c.isupper() for c in password):
            score += 1
        else:
            feedback.append("❌ Katta harf (A-Z) qo'shing")
        
        if any(c.islower() for c in password):
            score += 1
        else:
            feedback.append("❌ Kichik harf (a-z) qo'shing")
        
        if any(c.isdigit() for c in password):
            score += 1
        else:
            feedback.append("❌ Raqam (0-9) qo'shing")
        
        if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
            score += 1
        else:
            feedback.append("❌ Maxsus belgi (!@#$) qo'shing")
        
        strength_levels = {
            1: "❌ Juda Zaif",
            2: "🔴 Zaif",
            3: "🟡 O'rta",
            4: "🟢 Kuchli",
            5: "✅ Juda Kuchli"
        }
        
        return {
            "strength": strength_levels.get(score, "Unknown"),
            "score": f"{score}/5",
            "feedback": feedback
        }
    
    @staticmethod
    def generate_random_password(length=16):
        """Tasodifiy parol yaratish"""
        characters = string.ascii_letters + string.digits + "!@#$%^&*"
        password = ''.join(secrets.choice(characters) for _ in range(length))
        return password

class NetworkTools:
    """Tarmoq va server tekshirish vositalar"""
    
    @staticmethod
    def geolocate_ip(ip):
        """IP manzilni geolokatsiya qilish"""
        try:
            response = requests.get(f"https://ipapi.co/{ip}/json/", timeout=10)
            if response.status_code == 200:
                data = response.json()
                return {
                    "status": "success",
                    "ip": data.get("ip"),
                    "city": data.get("city"),
                    "region": data.get("region"),
                    "country": data.get("country_name"),
                    "latitude": data.get("latitude"),
                    "longitude": data.get("longitude"),
                    "isp": data.get("org")
                }
            return {"status": "error"}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    @staticmethod
    def whois_lookup(domain):
        """WHOIS ma'lumotlarini olish"""
        try:
            import subprocess
            result = subprocess.run(
                ["whois", domain],
                capture_output=True,
                text=True,
                timeout=10
            )
            return {
                "status": "success",
                "domain": domain,
                "whois": result.stdout[:1000]  # First 1000 chars
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    @staticmethod
    def check_ssl_certificate(domain):
        """SSL sertifikatini tekshirish"""
        try:
            response = requests.get(f"https://{domain}", timeout=10)
            cert = response.raw.connection.sock.getpeercert()
            
            return {
                "status": "success",
                "domain": domain,
                "subject": cert.get("subject"),
                "issuer": cert.get("issuer"),
                "version": cert.get("version")
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    @staticmethod
    def port_scan(host, ports=[80, 443, 22, 21, 25, 3306, 5432, 8080]):
        """Portlarni skanerlash"""
        import socket
        open_ports = []
        
        for port in ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((host, port))
                
                if result == 0:
                    open_ports.append(port)
                sock.close()
            except:
                pass
        
        return {
            "status": "success",
            "host": host,
            "open_ports": open_ports
        }

class TelegramTools:
    """Telegram-specific utilities"""
    
    @staticmethod
    def validate_telegram_id(user_id):
        """Telegram ID validligi"""
        try:
            uid = int(user_id)
            if 1 <= uid <= 2147483647:
                return {"status": "valid", "id": uid}
            return {"status": "invalid", "id": user_id}
        except:
            return {"status": "invalid", "id": user_id}
    
    @staticmethod
    def validate_username(username):
        """Username validligi"""
        import re
        if re.match(r'^[a-zA-Z0-9_]{4,32}$', username):
            return {"status": "valid", "username": username}
        return {"status": "invalid", "username": username}

class AITools:
    """AI va LLM utilities"""
    
    @staticmethod
    def get_ai_response(question, model="groq"):
        """AI javobini olish"""
        try:
            if model == "groq":
                # Groq API
                from groq import Groq
                client = Groq(api_key=GROQ_API_KEY)
                
                message = client.chat.completions.create(
                    messages=[
                        {
                            "role": "user",
                            "content": question
                        }
                    ],
                    model="mixtral-8x7b-32768",
                )
                
                return {
                    "status": "success",
                    "response": message.choices[0].message.content
                }
            
            elif model == "openai":
                # OpenAI API
                import openai
                openai.api_key = OPENAI_API_KEY
                
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "user", "content": question}
                    ]
                )
                
                return {
                    "status": "success",
                    "response": response.choices[0].message.content
                }
        
        except Exception as e:
            return {"status": "error", "message": str(e)}
