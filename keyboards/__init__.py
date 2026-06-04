from __future__ import annotations

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup


def get_main_menu_keyboard() -> ReplyKeyboardMarkup:
    """Main menu keyboard with all buttons."""
    keyboard = [
        ["📢 Kanal", "📰 Cyber News", "🛡 OSINT Tools"],
        ["🌐 IP Lookup", "🔍 Username Search", "🌍 Domain Lookup"],
        ["� Email Lookup", "🦠 Hash Lookup", "�📚 Kurslar"],
        ["🧩 Quiz", "🏆 Reyting", "ℹ️ Ma'lumot"],
    ]
    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        one_time_keyboard=False,
    )


def get_channel_keyboard(channel_url: str) -> InlineKeyboardMarkup:
    """Channel inline keyboard."""
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton(text="🔗 Kanalga o'tish", url=channel_url)]]
    )


def get_osint_keyboard() -> InlineKeyboardMarkup:
    """OSINT tools inline keyboard."""
    keyboard = [
        [
            InlineKeyboardButton(text="🔍 Shodan", callback_data="osint_shodan"),
            InlineKeyboardButton(text="🔐 Have I Been Pwned", callback_data="osint_pwned"),
        ],
        [
            InlineKeyboardButton(text="🦠 VirusTotal", callback_data="osint_virustotal"),
            InlineKeyboardButton(text="🌐 Censys", callback_data="osint_censys"),
        ],
        [
            InlineKeyboardButton(text="📧 Hunter.io", callback_data="osint_hunter"),
            InlineKeyboardButton(text="🔍 URLScan", callback_data="osint_urlscan"),
        ],
        [
            InlineKeyboardButton(text="🔒 SecurityTrails", callback_data="osint_securitytrails"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_courses_keyboard() -> InlineKeyboardMarkup:
    """Courses inline keyboard."""
    keyboard = [
        [
            InlineKeyboardButton(text="🐍 Python", callback_data="course_python"),
            InlineKeyboardButton(text="🐧 Linux", callback_data="course_linux"),
        ],
        [
            InlineKeyboardButton(text="🌐 Networking", callback_data="course_networking"),
            InlineKeyboardButton(text="🔒 Cyber Security", callback_data="course_cyber"),
        ],
        [
            InlineKeyboardButton(text="🛡 OSINT", callback_data="course_osint"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_quiz_keyboard(question_id: int) -> InlineKeyboardMarkup:
    """Quiz answer keyboard."""
    keyboard = [
        [
            InlineKeyboardButton(text="A", callback_data=f"quiz_{question_id}_A"),
            InlineKeyboardButton(text="B", callback_data=f"quiz_{question_id}_B"),
        ],
        [
            InlineKeyboardButton(text="C", callback_data=f"quiz_{question_id}_C"),
            InlineKeyboardButton(text="D", callback_data=f"quiz_{question_id}_D"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_back_keyboard() -> InlineKeyboardMarkup:
    """Back to main menu keyboard."""
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton(text="🔙 Orqaga", callback_data="back_main")]]
    )
