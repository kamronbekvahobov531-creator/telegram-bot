# 🔐 Cyber Security Telegram Bot

Professional kiberxavfsizlik, OSINT va texnologiyalar uchun Telegram bot.

## 🚀 Xususiyatlar

### Asosiy Funktsiyalar
- **📢 Kanal** - Telegram kanalga tez o'tish
- **📰 Cyber News** - Kiberxavfsizlik yangiliklari
- **🛡 OSINT** - OSINT vositalari (Shodan, Have I Been Pwned, Hunter.io, Censys, VirusTotal)
- **🌐 IP Check** - IP manzil ma'lumotlari (davlat, shahar, ISP, ASN)
- **🔍 Username Search** - Platformalarda username qidirish
- **📚 Kurslar** - Python, Linux, Networking, Cyber Security, OSINT kurslari
- **🧩 Quiz** - Bilimni sinash (savol-javob tizimi)
- **🏆 Reyting** - Top 10 foydalanuvchi
- **ℹ️ Ma'lumot** - Bot haqida ma'lumot

### Admin Panel
Faqat ADMIN_ID ishlata oladi:
- `/stats` - Bot statistikasi
- `/statistika` - Statistika (o'zbekcha)
- `/news_add` - Yangilik qo'shish
- `/course_add` - Kurs qo'shish
- `/broadcast` - Barcha foydalanuvchilarga xabar yuborish
- `/users` - Foydalanuvchilar ro'yxati

## 📋 Talablar

- Python 3.12+
- python-telegram-bot v21+
- SQLite
- aiohttp

## 🛠️ O'rnatish

1. Repositoryni klonlang:
```bash
cd /home/kamronbek/Desktop/telegram\ bot\ web
```

2. Virtual environment yaratish:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# yoki
.venv\Scripts\activate  # Windows
```

3. Dependensiyalarni o'rnatish:
```bash
pip install -r requirements.txt
```

4. `.env` faylni sozlash:
```bash
TOKEN=your_bot_token_here
ADMIN_ID=your_telegram_id
CHANNEL_URL=https://t.me/DARKRrot
```

**Eslatma:** ADMIN_ID olish uchun @userinfobot ga yozing.

## ▶️ Ishga tushirish

```bash
python bot.py
```

## 📁 Loyiha Tuzilishi

```
project/
├── bot.py              # Asosiy bot fayli
├── config.py           # Konfiguratsiya
├── database.py         # SQLite ma'lumotlar bazasi
├── handlers/           # Handlerlar
│   ├── __init__.py
│   ├── commands.py     # Komanda handlerlari
│   ├── menu.py         # Menyu handlerlari
│   ├── callback.py     # Callback handlerlari
│   └── admin.py        # Admin handlerlari
├── keyboards/          # Klaviaturalar
│   └── __init__.py
├── utils/              # Yordamchi funksiyalar
│   └── __init__.py
├── logs/               # Log fayllari
├── .env                # Environment o'zgaruvchilari
├── requirements.txt    # Dependensiyalar
├── bot.db             # SQLite ma'lumotlar bazasi (avtomatik)
└── README.md          # Hujjatlar
```

## 🗄️ Ma'lumotlar Bazasi

Bot avtomatik quyidagi jadvallarni yaratadi:
- `users` - Foydalanuvchilar
- `news` - Yangiliklar
- `courses` - Kurslar
- `quiz_questions` - Quiz savollari
- `quiz_results` - Quiz natijalari

## 🔒 Xavfsizlik

- SQL Injection himoyasi (parameterized queries)
- Error logging
- Async handlers
- Try/Except bloklari
- Crash prevention

## 📊 Statistika

Bot quyidagi statistikalarni avtomatik hisoblaydi:
- Jami foydalanuvchilar
- Bugun qo'shilganlar
- Oylik obunachilar
- Yillik foydalanuvchilar
- Quiz ishlaganlar

## 🧪 Quiz Tizimi

Quiz tizimi quyidagicha ishlaydi:
1. Tasodifiy savol tanlanadi
2. Foydalanuvchi javob beradi (A, B, C, D)
3. To'g'ri javob uchun ball beriladi
4. Natijalar bazaga saqlanadi
5. Reytingda ko'rsatiladi

## 📝 Admin Qo'llanma

### Yangilik Qo'shish
```
/news_add
[Sarlavha]
[Mazmun]
```

### Kurs Qo'shish
```
/course_add
[Sarlavha]
[Tavsif]
[Kategoriya: Python/Linux/Networking/Cyber Security/OSINT]
```

### Broadcast
```
/broadcast
[Xabar]
```

## 🐛 Debugging

Log fayllari `logs/error.log` da saqlanadi.

## 📞 Bog'lanish

Savollaringiz bo'lsa kanalimizga yozing: https://t.me/DARKRrot

## 📄 Litsenziya

Bu loyiha ochiq kodli va bepul.

