# 🚀 Botni Cloudga Deploy Qilish

## Render.com (Bepul) ga Deploy Qilish

### 1. GitHub ga yuklash

```bash
cd /home/kamronbek/Desktop/telegram\ bot\ web
git init
git add .
git commit -m "Initial commit"
```

GitHub da yangi repository yaratib, quyidagilarni bajaring:

```bash
git remote add origin https://github.com/USERNAME/REPO-NAME.git
git branch -M main
git push -u origin main
```

### 2. Render.com ga kirish

1. https://render.com ga o'ting
2. Sign up qiling (GitHub bilan)
3. "New +" tugmasini bosing
4. "Web Service" ni tanlang

### 3. Repositoryni ulash

1. GitHub repositoryingizni tanlang
2. Quyidagi sozlamalarni kiriting:

**Name:** cyber-security-bot
**Region:** Oregon (US West)
**Branch:** main
**Runtime:** Python 3
**Build Command:** `pip install -r requirements.txt`
**Start Command:** `python bot.py`

### 4. Environment Variables

Quyidagi environment variablesni qo'shing:

- `TOKEN`: Sizning bot tokeningiz
- `ADMIN_ID`: Sizning Telegram IDingiz
- `CHANNEL_URL`: https://t.me/DARKRrot

### 5. Deploy

"Create Web Service" tugmasini bosing. Bot avtomatik deploy bo'ladi.

## Railway.app (Bepul) ga Deploy Qilish

### 1. GitHub ga yuklash (yuqoridagi kabi)

### 2. Railway.app ga kirish

1. https://railway.app ga o'ting
2. GitHub bilan login qiling
3. "New Project" -> "Deploy from GitHub repo"

### 3. Repositoryni tanlang va deploy qiling

### 4. Environment Variables

Settings -> Variables ga quyidagilarni qo'shing:

- `TOKEN`
- `ADMIN_ID`
- `CHANNEL_URL`

## Muhim Eslatmalar

- Bot tokeningizni hech kimga bermang
- ADMIN_ID olish uchun @userinfobot ga yozing
- Deploy tugagach, bot URLini oling va webhook sozlash shart bo'lishi mumkin
