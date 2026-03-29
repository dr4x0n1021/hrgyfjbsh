# 🤝 Loyihaga Hissa Qo'shish

Barcha hissa qo'shganlar uchun rahmat! Quyida ko'rsatilgan qoidalarga amal qiling.

## 📋 Qanday Hissa Qo'shish Mumkin?

1. **Bug Report** - Xatolarni xabar berish
2. **Feature Request** - Yangi funktsiyalarni taklif qilish
3. **Code Contribution** - Kodda hissa qo'shish
4. **Documentation** - Hujjatlarni yaxshilash

## 🛠️ Lokal Development

### 1. Fork qilish
```bash
git clone https://github.com/YOUR-USERNAME/dr4x0n-bots.git
cd dr4x0n-bots
```

### 2. Feature branch yaratish
```bash
git checkout -b feature/your-feature-name
```

### 3. Codingni boshlash
```bash
# Virtual env
python -m venv venv
source venv/bin/activate

# Dependencies
pip install -r requirements.txt

# Tests
python test_bot.py
```

### 4. Changes qilish
- Code style: PEP 8
- Docstrings: Clear va inglizcha
- Comments: O'zbek/Inglizcha
- Tests: Barcha yangi features uchun

### 5. Commit qilish
```bash
git add .
git commit -m "feat: add new feature"

# Commit messages:
# feat:    Yangi funktsiya
# fix:     Bug fix
# docs:    Dokumentatsiya
# style:   Code style
# refactor: Restruktureering
# test:    Testing
# chore:   Build/dependency updates
```

### 6. Push qilish
```bash
git push origin feature/your-feature-name
```

### 7. Pull Request yaratish
1. GitHub-ga o'ting
2. "Compare & pull request" tugmasini bosing
3. Description yozing
4. Submit qiling

## 📝 PR Tavsifi - Shabloni

```markdown
## Description
Nima qilindi?

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## How Has This Been Tested?
Qanday test qildingiz?

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] No new warnings generated
```

## 🎯 Code Style Guidelines

### Python Style
```python
# Good
def calculate_total(items):
    """Jami summasini hisoblash"""
    return sum(item['price'] for item in items)

# Bad
def calc(i):
    s = 0
    for x in i:
        s = s + x['p']
    return s
```

### Naming Conventions
```python
# Classes: PascalCase
class UserManager:
    pass

# Functions: snake_case
def get_user_balance(user_id):
    pass

# Constants: UPPER_CASE
MAX_USERS = 1000

# Private: _leading_underscore
def _internal_method():
    pass
```

### Docstrings
```python
def check_email(email):
    """Email validligi tekshirish
    
    Args:
        email (str): Email manzili
    
    Returns:
        dict: {
            "status": "valid/invalid",
            "email": email,
            "message": "description"
        }
    """
    pass
```

## 🧪 Testing

```bash
# Barcha tests
python -m pytest test_bot.py

# Specific test
python -m pytest test_bot.py::TestSecurityTools::test_email_validation

# Coverage
python -m pytest --cov=. test_bot.py
```

## 🐛 Bug Report

GitHub Issues-da:

```markdown
# Title: [BUG] Descriptive title

## Description
Muammoni tasvirlab bering

## To Reproduce
1. Boshlash uchun qadamlar...
2. ...
3. Xato sodir bo'ladi

## Expected behavior
Kutilgan natija

## Actual behavior
Haqiqiy natija

## Environment
- Python version:
- OS:
- Bot version:

## Screenshots/Logs
Rasm yoki log fayli
```

## 💡 Feature Request

```markdown
# Title: [FEATURE] Descriptive title

## Description
Yangi funktsiya tavsifi

## Use Case
Foydalanish holati

## Proposed Solution
Qanday qilish mumkin?

## Alternatives
Boshqa variantlar?
```

## 📚 Documentation

- README.md - Asosiy dokumentatsiya
- DEPLOYMENT.md - Deploy qo'llanmasi
- Inline comments - Kod talaffuzi
- Docstrings - Funktsiya tavsifi

## ✅ PR Requirements

- [ ] Code review o'tildi
- [ ] Tests yozildi
- [ ] Documentation updated
- [ ] Linting passed
- [ ] No conflicts
- [ ] 2+ approvals
- [ ] CI/CD passed

## 🚀 Release Process

1. Version number o'zgarishi (MAJOR.MINOR.PATCH)
2. CHANGELOG.md update
3. Tag yaratish
4. Release notes
5. Deploy Render-ga

## 📞 Questions?

- Issues: GitHub Issues
- Discussions: GitHub Discussions
- Email: dr4x0n@example.com

---

**🎉 O'z vaqtingizni aytoqanizga rahmat va sevamlarga mubaroklar!**
