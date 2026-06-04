from __future__ import annotations

import logging

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from database import get_courses, get_user_by_telegram_id, record_quiz_result


async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle inline keyboard callbacks."""
    if not update.callback_query or not update.callback_query.message:
        return

    query = update.callback_query
    await query.answer()

    data = query.data

    # OSINT callbacks
    if data.startswith("osint_"):
        await handle_osint_callback(query, data)
        return

    # Course callbacks
    if data.startswith("course_"):
        await handle_course_callback(query, data)
        return

    # Quiz callbacks
    if data.startswith("quiz_"):
        await handle_quiz_callback(query, data, context)
        return

    # Back to main menu
    if data == "back_main":
        from keyboards import get_main_menu_keyboard

        reply_markup = get_main_menu_keyboard()
        await query.message.edit_text(
            "🔐 <b>Cyber Security Hub</b>\n\n"
            "Asosiy menyuga qaytdingiz.",
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML,
        )
        return


async def handle_osint_callback(query, data: str) -> None:
    """Handle OSINT tool callbacks."""
    osint_tools = {
        "osint_shodan": {
            "name": "Shodan",
            "description": "Shodan - Internet qurilmalari va xizmatlarini qidirish uchun kuchli vosita. "
            "U IoT qurilmalari, serverlar, routerlar va boshqa qurilmalarni topish imkonini beradi.",
            "url": "https://www.shodan.io",
        },
        "osint_pwned": {
            "name": "Have I Been Pwned",
            "description": "Have I Been Pwned - Ma'lumot sizni o'z ichiga olganmi? "
            "Email manzilingizni tekshirib, ma'lumot sizni o'z ichiga olgan ma'lumotlar bazalarini ko'rsatadi.",
            "url": "https://haveibeenpwned.com",
        },
        "osint_virustotal": {
            "name": "VirusTotal",
            "description": "VirusTotal - Fayllar va URL'larni tekshirish uchun vosita. "
            "Ko'plab antivirus dvigatellari bilan skan qiladi va xavf darajasini ko'rsatadi.",
            "url": "https://www.virustotal.com",
        },
        "osint_censys": {
            "name": "Censys",
            "description": "Censys - Internet ma'lumotlarini tahlil qilish uchun vosita. "
            "Internet qurilmalari, sertifikatlar va domenlar haqida ma'lumot beradi.",
            "url": "https://censys.io",
        },
        "osint_hunter": {
            "name": "Hunter.io",
            "description": "Hunter.io - Email ma'lumotlarini topish uchun vosita. "
            "Kompaniya email manzillarini va aloqa ma'lumotlarini topish imkonini beradi.",
            "url": "https://hunter.io",
        },
        "osint_urlscan": {
            "name": "URLScan",
            "description": "URLScan - URL va veb-saytlarni skan qilish uchun vosita. "
            "Xavfli skriptlar, phishing va boshqa tahdidlarni aniqlaydi.",
            "url": "https://urlscan.io",
        },
        "osint_securitytrails": {
            "name": "SecurityTrails",
            "description": "SecurityTrails - DNS va domen ma'lumotlarini tahlil qilish uchun vosita. "
            "WHOIS, DNS va boshqa domen ma'lumotlarini taqdim etadi.",
            "url": "https://securitytrails.com",
        },
    }

    tool = osint_tools.get(data)
    if tool:
        text = (
            f"🛡 <b>{tool['name']}</b>\n\n"
            f"{tool['description']}\n\n"
            f"🔗 <a href=\"{tool['url']}\">Saytga o'tish</a>"
        )
        from keyboards import get_back_keyboard

        await query.message.edit_text(text, reply_markup=get_back_keyboard(), parse_mode=ParseMode.HTML)


async def handle_course_callback(query, data: str) -> None:
    """Handle course callbacks."""
    course_mapping = {
        "course_python": "Python",
        "course_linux": "Linux",
        "course_networking": "Networking",
        "course_cyber": "Cyber Security",
        "course_osint": "OSINT",
    }

    category = course_mapping.get(data)
    if category:
        try:
            courses = get_courses(category=category)
            if courses:
                text = f"📚 <b>{category} Kurslari</b>\n\n"
                for idx, course in enumerate(courses, 1):
                    text += f"{idx}. <b>{course['title']}</b>\n"
                    text += f"{course['description']}\n\n"
            else:
                text = f"📚 <b>{category}</b>\n\nHozircha kurslar yo'q."
        except Exception:
            logging.exception("Error getting courses")
            text = "⚠️ Kurslarni yuklashda xatolik."

        from keyboards import get_back_keyboard

        await query.message.edit_text(text, reply_markup=get_back_keyboard(), parse_mode=ParseMode.HTML)


async def handle_quiz_callback(query, data: str, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle quiz answer callbacks."""
    user = query.from_user
    if not user:
        return

    # Parse callback data: quiz_{question_id}_{answer}
    parts = data.split("_")
    if len(parts) != 3:
        return

    question_id = int(parts[1])
    answer = parts[2]

    # Get current question from context
    current_question = context.user_data.get("current_question")
    if not current_question or current_question["id"] != question_id:
        await query.message.edit_text("⚠️ Savol muddati tugadi.")
        return

    # Check if answer is correct
    is_correct = answer == current_question["correct_answer"]

    # Get user from database
    db_user = get_user_by_telegram_id(user.id)
    if not db_user:
        await query.message.edit_text("⚠️ Avval /start buyrug'ini bosing.")
        return

    # Record result
    record_quiz_result(db_user["id"], question_id, is_correct)

    # Show result
    if is_correct:
        result_text = (
            f"✅ <b>To'g'ri!</b>\n\n"
            f"Javob: {answer}\n"
            f"Sizning ballingiz: {db_user['quiz_score'] + 1}"
        )
    else:
        result_text = (
            f"❌ <b>Noto'g'ri!</b>\n\n"
            f"Sizning javobingiz: {answer}\n"
            f"To'g'ri javob: {current_question['correct_answer']}\n"
            f"Sizning ballingiz: {db_user['quiz_score']}"
        )

    from keyboards import get_back_keyboard

    await query.message.edit_text(result_text, reply_markup=get_back_keyboard(), parse_mode=ParseMode.HTML)
    context.user_data.pop("current_question", None)
