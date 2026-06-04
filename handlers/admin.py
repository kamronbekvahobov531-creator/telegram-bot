from __future__ import annotations

import logging

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes, ConversationHandler

from config import load_settings
from database import (
    get_monthly_subscribers,
    get_quiz_participants,
    get_stats,
    get_today_users,
    get_total_users,
)
from keyboards import get_main_menu_keyboard


async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /stats command - Admin only."""
    user = update.effective_user
    if not user or not update.message:
        return

    settings = load_settings()
    if user.id != settings.admin_id:
        await update.message.reply_text("⛔ Ruxsat yo'q.")
        return

    try:
        total = get_total_users()
        today, month, year = get_stats()
        monthly = get_monthly_subscribers()
        today_users = get_today_users()
        quiz_participants = get_quiz_participants()
    except Exception:
        logging.exception("Admin stats error")
        await update.message.reply_text("⚠️ Statistika chiqarishda xatolik bo'ldi.")
        return

    msg = (
        "📊 <b>BOT STATISTIKASI</b>\n\n"
        f"👥 Jami foydalanuvchilar: <b>{total}</b>\n"
        f"📅 Bugun qo'shilganlar: <b>{today}</b>\n"
        f"📆 Shu oy qo'shilganlar: <b>{month}</b>\n"
        f"📈 Shu yil qo'shilganlar: <b>{year}</b>\n"
        f"📊 Oylik obunachilar: <b>{monthly}</b>\n"
        f"🏆 Quiz ishlaganlar: <b>{quiz_participants}</b>"
    )

    await update.message.reply_text(msg, parse_mode=ParseMode.HTML)


async def statistika_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /statistika command - Uzbek version of /stats."""
    return await stats_command(update, context)


# News adding conversation states
WAITING_NEWS_TITLE, WAITING_NEWS_CONTENT = range(2)


async def news_add_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Start news adding conversation - Admin only."""
    user = update.effective_user
    if not user or not update.message:
        return ConversationHandler.END

    settings = load_settings()
    if user.id != settings.admin_id:
        await update.message.reply_text("⛔ Ruxsat yo'q.")
        return ConversationHandler.END

    await update.message.reply_text(
        "📰 <b>Yangilik qo'shish</b>\n\n"
        "Yangilik sarlavhasini kiriting:",
        parse_mode=ParseMode.HTML,
    )
    return WAITING_NEWS_TITLE


async def news_title_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle news title input."""
    if not update.message:
        return ConversationHandler.END

    title = (update.message.text or "").strip()
    if not title:
        await update.message.reply_text("⚠️ Sarlavha bo'sh bo'lishi mumkin emas. Qaytadan urinib ko'ring:")
        return WAITING_NEWS_TITLE

    context.user_data["news_title"] = title
    await update.message.reply_text("✅ Sarlavha qabul qilindi.\n\nYangilik mazmunini kiriting:")
    return WAITING_NEWS_CONTENT


async def news_content_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle news content input."""
    if not update.message:
        return ConversationHandler.END

    content = (update.message.text or "").strip()
    if not content:
        await update.message.reply_text("⚠️ Mazmun bo'sh bo'lishi mumkin emas. Qaytadan urinib ko'ring:")
        return WAITING_NEWS_CONTENT

    title = context.user_data.get("news_title", "")
    from database import add_news

    if add_news(title, content):
        await update.message.reply_text(
            "✅ Yangilik muvaffaqiyatli qo'shildi!",
            reply_markup=get_main_menu_keyboard(),
        )
    else:
        await update.message.reply_text("⚠️ Yangilik qo'shishda xatolik yuz berdi.")

    context.user_data.pop("news_title", None)
    return ConversationHandler.END


async def news_cancel_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Cancel news adding."""
    context.user_data.pop("news_title", None)
    await update.message.reply_text(
        "❌ Yangilik qo'shish bekor qilindi.",
        reply_markup=get_main_menu_keyboard(),
    )
    return ConversationHandler.END


# Course adding conversation states
WAITING_COURSE_TITLE, WAITING_COURSE_DESCRIPTION, WAITING_COURSE_CATEGORY = range(3)


async def course_add_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Start course adding conversation - Admin only."""
    user = update.effective_user
    if not user or not update.message:
        return ConversationHandler.END

    settings = load_settings()
    if user.id != settings.admin_id:
        await update.message.reply_text("⛔ Ruxsat yo'q.")
        return ConversationHandler.END

    await update.message.reply_text(
        "📚 <b>Kurs qo'shish</b>\n\n"
        "Kurs sarlavhasini kiriting:",
        parse_mode=ParseMode.HTML,
    )
    return WAITING_COURSE_TITLE


async def course_title_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle course title input."""
    if not update.message:
        return ConversationHandler.END

    title = (update.message.text or "").strip()
    if not title:
        await update.message.reply_text("⚠️ Sarlavha bo'sh bo'lishi mumkin emas. Qaytadan urinib ko'ring:")
        return WAITING_COURSE_TITLE

    context.user_data["course_title"] = title
    await update.message.reply_text("✅ Sarlavha qabul qilindi.\n\nKurs tavsifini kiriting:")
    return WAITING_COURSE_DESCRIPTION


async def course_description_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle course description input."""
    if not update.message:
        return ConversationHandler.END

    description = (update.message.text or "").strip()
    if not description:
        await update.message.reply_text("⚠️ Tavsif bo'sh bo'lishi mumkin emas. Qaytadan urinib ko'ring:")
        return WAITING_COURSE_DESCRIPTION

    context.user_data["course_description"] = description
    await update.message.reply_text(
        "✅ Tavsif qabul qilindi.\n\n"
        "Kurs kategoriyasini tanlang:\n"
        "Python, Linux, Networking, Cyber Security, OSINT"
    )
    return WAITING_COURSE_CATEGORY


async def course_category_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle course category input."""
    if not update.message:
        return ConversationHandler.END

    category = (update.message.text or "").strip()
    valid_categories = ["Python", "Linux", "Networking", "Cyber Security", "OSINT"]
    
    if category not in valid_categories:
        await update.message.reply_text(
            f"⚠️ Noto'g'ri kategoriya. Quyidagilardan birini tanlang:\n{', '.join(valid_categories)}"
        )
        return WAITING_COURSE_CATEGORY

    title = context.user_data.get("course_title", "")
    description = context.user_data.get("course_description", "")
    from database import add_course

    if add_course(title, description, category):
        await update.message.reply_text(
            "✅ Kurs muvaffaqiyatli qo'shildi!",
            reply_markup=get_main_menu_keyboard(),
        )
    else:
        await update.message.reply_text("⚠️ Kurs qo'shishda xatolik yuz berdi.")

    context.user_data.pop("course_title", None)
    context.user_data.pop("course_description", None)
    return ConversationHandler.END


async def course_cancel_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Cancel course adding."""
    context.user_data.pop("course_title", None)
    context.user_data.pop("course_description", None)
    await update.message.reply_text(
        "❌ Kurs qo'shish bekor qilindi.",
        reply_markup=get_main_menu_keyboard(),
    )
    return ConversationHandler.END


# Broadcast conversation states
WAITING_BROADCAST_MESSAGE = range(1)


async def broadcast_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Start broadcast conversation - Admin only."""
    user = update.effective_user
    if not user or not update.message:
        return ConversationHandler.END

    settings = load_settings()
    if user.id != settings.admin_id:
        await update.message.reply_text("⛔ Ruxsat yo'q.")
        return ConversationHandler.END

    await update.message.reply_text(
        "📢 <b>Broadcast</b>\n\n"
        "Barcha foydalanuvchilarga yuboriladigan xabarni kiriting:",
        parse_mode=ParseMode.HTML,
    )
    return WAITING_BROADCAST_MESSAGE


async def broadcast_message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle broadcast message input."""
    if not update.message:
        return ConversationHandler.END

    message = (update.message.text or "").strip()
    if not message:
        await update.message.reply_text("⚠️ Xabar bo'sh bo'lishi mumkin emas. Qaytadan urinib ko'ring:")
        return WAITING_BROADCAST_MESSAGE

    from database import get_all_users

    users = get_all_users()
    sent_count = 0
    failed_count = 0

    await update.message.reply_text(f"📤 Xabar {len(users)} foydalanuvchiga yuborilmoqda...")

    for user_data in users:
        try:
            await context.bot.send_message(chat_id=user_data["telegram_id"], text=message)
            sent_count += 1
        except Exception as e:
            logging.error(f"Failed to send to {user_data['telegram_id']}: {e}")
            failed_count += 1

    result_message = (
        f"✅ Broadcast tugadi!\n\n"
        f"📤 Yuborildi: {sent_count}\n"
        f"❌ Xatolik: {failed_count}"
    )
    await update.message.reply_text(result_message, reply_markup=get_main_menu_keyboard())
    return ConversationHandler.END


async def broadcast_cancel_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Cancel broadcast."""
    await update.message.reply_text(
        "❌ Broadcast bekor qilindi.",
        reply_markup=get_main_menu_keyboard(),
    )
    return ConversationHandler.END


async def users_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /users command - Admin only."""
    user = update.effective_user
    if not user or not update.message:
        return

    settings = load_settings()
    if user.id != settings.admin_id:
        await update.message.reply_text("⛔ Ruxsat yo'q.")
        return

    from database import get_all_users

    users = get_all_users()
    
    if not users:
        await update.message.reply_text("👥 Foydalanuvchilar yo'q.")
        return

    text = f"👥 <b>Foydalanuvchilar ({len(users)})</b>\n\n"
    for idx, user_data in enumerate(users[:50], 1):  # Limit to first 50
        text += f"{idx}. ID: {user_data['telegram_id']}\n"
    
    if len(users) > 50:
        text += f"\n... va yana {len(users) - 50} ta foydalanuvchi."

    await update.message.reply_text(text, parse_mode=ParseMode.HTML)
