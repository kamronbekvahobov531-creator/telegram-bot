from __future__ import annotations

import logging
from datetime import datetime

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from database import (
    get_monthly_subscribers,
    get_quiz_participants,
    get_stats,
    get_today_users,
    get_total_users,
)
from keyboards import get_main_menu_keyboard


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /start command."""
    user = update.effective_user
    if not user or not update.message:
        return

    from database import upsert_user_start

    telegram_id = user.id
    full_name = (user.full_name or "").strip() or "Unknown"
    username = user.username

    inserted = False
    try:
        inserted = upsert_user_start(
            telegram_id=telegram_id,
            full_name=full_name,
            username=username,
        )
    except Exception:
        logging.exception("DB error in /start")

    # Get statistics for welcome message
    try:
        total_users = get_total_users()
        monthly = get_monthly_subscribers()
        today = get_today_users()
    except Exception:
        total_users = monthly = today = 0
        logging.exception("Error getting stats")

    reply_markup = get_main_menu_keyboard()

    welcome_message = (
        "🔐 <b>Cyber Security Hub</b>\n\n"
        "Kiberxavfsizlik, OSINT va texnologiyalar olamiga xush kelibsiz.\n\n"
        f"📈 Oylik obunachilar: <b>{monthly}</b>\n"
        f"👥 Jami foydalanuvchilar: <b>{total_users}</b>\n"
        f"📅 Bugun qo'shilganlar: <b>{today}</b>\n\n"
        "━━━━━━━━━━━━━━━━━━━\n\n"
        "Quyidagi menyudan foydalaning:"
    )

    if inserted:
        welcome_message += "\n\n✅ Siz birinchi marta ro'yxatdan o'tdingiz."

    await update.message.reply_text(
        welcome_message,
        reply_markup=reply_markup,
        parse_mode=ParseMode.HTML,
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /help command."""
    if not update.message:
        return

    help_text = (
        "🆘 <b>Yordam</b>\n\n"
        "Botdan foydalanish uchun quyidagi tugmalardan foydalaning:\n\n"
        "📢 <b>Kanal</b> - Bizning kanalimizga o'ting\n"
        "📰 <b>Cyber News</b> - Kiberxavfsizlik yangiliklari\n"
        "🛡 <b>OSINT</b> - OSINT vositalari\n"
        "🌐 <b>IP Check</b> - IP manzil ma'lumotlari\n"
        "🔍 <b>Username Search</b> - Username qidirish\n"
        "📚 <b>Kurslar</b> - Ta'lim kurslari\n"
        "🧩 <b>Quiz</b> - Bilimni sinash\n"
        "🏆 <b>Reyting</b> - Top foydalanuvchilar\n"
        "ℹ️ <b>Ma'lumot</b> - Bot haqida ma'lumot\n\n"
        "Admin uchun buyruqlar:\n"
        "/stats - Bot statistikasi\n"
        "/statistika - Statistika (o'zbekcha)\n"
        "/news_add - Yangilik qo'shish\n"
        "/course_add - Kurs qo'shish\n"
        "/broadcast - Xabar yuborish\n"
        "/users - Foydalanuvchilar ro'yxati"
    )

    await update.message.reply_text(help_text, parse_mode=ParseMode.HTML)
