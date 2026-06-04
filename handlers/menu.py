from __future__ import annotations

import logging

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes, ConversationHandler

from config import load_settings
from database import get_courses, get_news, get_top_users
from keyboards import (
    get_back_keyboard,
    get_channel_keyboard,
    get_courses_keyboard,
    get_osint_keyboard,
)
from services import (
    DomainLookupService,
    EmailLookupService,
    HashLookupService,
    IPLookupService,
    NewsService,
    UsernameSearchService,
)


async def menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle menu button presses."""
    if not update.message:
        return

    text = (update.message.text or "").strip()
    settings = load_settings()

    # Channel button
    if text == "📢 Kanal":
        channel_markup = get_channel_keyboard(settings.channel_url)
        await update.message.reply_text(
            "📢 Kanalga o'tish:",
            reply_markup=channel_markup,
        )
        return

    # Cyber News button
    if text == "📰 Cyber News":
        await update.message.reply_text(
            "📰 <b>Cyber News</b>\n\n"
            "Yangiliklar yuklanmoqda...",
            parse_mode=ParseMode.HTML,
        )
        try:
            news_list = await NewsService.get_latest_news(limit=10)
            if news_list:
                news_text = "📰 <b>Cyber News</b>\n\n"
                for idx, article in enumerate(news_list[:5], 1):
                    news_text += NewsService.format_article(article)
                    news_text += "\n"
                await update.message.reply_text(news_text, parse_mode=ParseMode.HTML)
            else:
                await update.message.reply_text("📰 Hozircha yangiliklar yo'q.")
        except Exception:
            logging.exception("Error getting news")
            await update.message.reply_text("⚠️ Yangiliklarni yuklashda xatolik.")
        return

    # OSINT Tools button
    if text == "🛡 OSINT Tools":
        osint_markup = get_osint_keyboard()
        osint_text = (
            "🛡 <b>OSINT Vositalari</b>\n\n"
            "Quyidagi OSINT vositalaridan foydalaning:\n\n"
            "🔍 <b>Shodan</b> - Internet qurilmalari va xizmatlarini qidirish\n"
            "🔐 <b>Have I Been Pwned</b> - Ma'lumot sizni o'z ichiga olganmi?\n"
            "🦠 <b>VirusTotal</b> - Fayllar va URL'larni tekshirish\n"
            "🌐 <b>Censys</b> - Internet ma'lumotlarini tahlil qilish\n"
            "📧 <b>Hunter.io</b> - Email ma'lumotlarini topish\n"
            "🔍 <b>URLScan</b> - URL skaneri\n"
            "🔒 <b>SecurityTrails</b> - DNS va domen ma'lumotlari"
        )
        await update.message.reply_text(osint_text, reply_markup=osint_markup, parse_mode=ParseMode.HTML)
        return

    # IP Lookup button
    if text == "🌐 IP Lookup":
        await update.message.reply_text(
            "🌐 <b>IP Lookup</b>\n\n"
            "IP manzilni tekshirish uchun IP manzilingizni yuboring.\n\n"
            "Masalan: 8.8.8.8",
            parse_mode=ParseMode.HTML,
        )
        context.user_data["waiting_for_ip"] = True
        return

    # Username Search button
    if text == "🔍 Username Search":
        await update.message.reply_text(
            "🔍 <b>Username Search</b>\n\n"
            "Username qidirish uchun usernameni yuboring.\n\n"
            "Masalan: johndoe",
            parse_mode=ParseMode.HTML,
        )
        context.user_data["waiting_for_username"] = True
        return

    # Domain Lookup button
    if text == "🌍 Domain Lookup":
        await update.message.reply_text(
            "🌍 <b>Domain Lookup</b>\n\n"
            "Domen ma'lumotlarini tekshirish uchun domen nomini yuboring.\n\n"
            "Masalan: google.com",
            parse_mode=ParseMode.HTML,
        )
        context.user_data["waiting_for_domain"] = True
        return

    # Email Lookup button
    if text == "📧 Email Lookup":
        await update.message.reply_text(
            "📧 <b>Email Lookup</b>\n\n"
            "Email ma'lumotlarini tekshirish uchun email manzilingizni yuboring.\n\n"
            "Masalan: example@gmail.com",
            parse_mode=ParseMode.HTML,
        )
        context.user_data["waiting_for_email"] = True
        return

    # Hash Lookup button
    if text == "🦠 Hash Lookup":
        await update.message.reply_text(
            "🦠 <b>Hash Lookup</b>\n\n"
            "Hashni tekshirish uchun hashni yuboring.\n\n"
            "MD5 (32 ta belgi), SHA1 (40 ta belgi), SHA256 (64 ta belgi)\n\n"
            "Masalan: d41d8cd98f00b204e9800998ecf8427e",
            parse_mode=ParseMode.HTML,
        )
        context.user_data["waiting_for_hash"] = True
        return

    # Courses button
    if text == "📚 Kurslar":
        courses_markup = get_courses_keyboard()
        courses_text = (
            "📚 <b>Kurslar</b>\n\n"
            "Quyidagi kurslardan birini tanlang:\n\n"
            "🐍 <b>Python</b> - Python dasturlash tili\n"
            "🐧 <b>Linux</b> - Linux operatsion tizimi\n"
            "🌐 <b>Networking</b> - Tarmoq texnologiyalari\n"
            "🔒 <b>Cyber Security</b> - Kiberxavfsizlik\n"
            "🛡 <b>OSINT</b> - Open Source Intelligence"
        )
        await update.message.reply_text(courses_text, reply_markup=courses_markup, parse_mode=ParseMode.HTML)
        return

    # Quiz button
    if text == "🧩 Quiz":
        from database import get_random_question, get_user_by_telegram_id

        user = update.effective_user
        if not user:
            return

        db_user = get_user_by_telegram_id(user.id)
        if not db_user:
            await update.message.reply_text("⚠️ Avval /start buyrug'ini bosing.")
            return

        question = get_random_question()
        if not question:
            await update.message.reply_text("🧩 Hozircha savollar yo'q.")
            return

        from keyboards import get_quiz_keyboard

        quiz_markup = get_quiz_keyboard(question["id"])
        quiz_text = (
            f"🧩 <b>Quiz</b>\n\n"
            f"{question['question']}\n\n"
            f"A) {question['option_a']}\n"
            f"B) {question['option_b']}\n"
            f"C) {question['option_c']}\n"
            f"D) {question['option_d']}"
        )
        context.user_data["current_question"] = question
        await update.message.reply_text(quiz_text, reply_markup=quiz_markup, parse_mode=ParseMode.HTML)
        return

    # Rating button
    if text == "🏆 Reyting":
        try:
            top_users = get_top_users(limit=10)
            if top_users:
                rating_text = "🏆 <b>Reyting - Top 10</b>\n\n"
                for idx, user_data in enumerate(top_users, 1):
                    name = user_data["full_name"]
                    score = user_data["quiz_score"]
                    rating_text += f"{idx}. {name} - {score} ball\n"
                await update.message.reply_text(rating_text, parse_mode=ParseMode.HTML)
            else:
                await update.message.reply_text("🏆 Hozircha reyting yo'q.")
        except Exception:
            logging.exception("Error getting rating")
            await update.message.reply_text("⚠️ Reytingni yuklashda xatolik.")
        return

    # Info button
    if text == "ℹ️ Ma'lumot":
        from datetime import datetime

        info_text = (
            "ℹ️ <b>Ma'lumot</b>\n\n"
            "🤖 <b>Bot haqida</b>\n\n"
            "Bu bot - kiberxavfsizlik, OSINT va texnologiyalar olamiga "
            "bag'ishlangan professional Telegram bot.\n\n"
            "📢 <b>Kanal</b>\n"
            f"{settings.channel_url}\n\n"
            "👨‍💻 <b>Admin</b>\n"
            "Admin bilan bog'lanish uchun kanalimizga yozing.\n\n"
            f"🕒 Server vaqti: {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}"
        )
        await update.message.reply_text(info_text, parse_mode=ParseMode.HTML)
        return


async def ip_check_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle IP check input."""
    if not update.message or not context.user_data.get("waiting_for_ip"):
        return

    ip_address = (update.message.text or "").strip()
    context.user_data["waiting_for_ip"] = False

    if not IPLookupService.validate_ip(ip_address):
        await update.message.reply_text("⚠️ Noto'g'ri IP format. Qaytadan urinib ko'ring.")
        return

    await update.message.reply_text("🔍 IP manzil tekshirilmoqda...")

    result = await IPLookupService.lookup(ip_address)

    if "error" in result:
        await update.message.reply_text(f"⚠️ {result['error']}")
    else:
        ip_text = (
            f"🌐 <b>IP Ma'lumotlari</b>\n\n"
            f"📍 <b>Davlat:</b> {result['country']}\n"
            f"🏙️ <b>Shahar:</b> {result['city']}\n"
            f"🏢 <b>Region:</b> {result['region']}\n"
            f"📡 <b>ISP:</b> {result['isp']}\n"
            f"🔢 <b>ASN:</b> {result['asn']}\n"
            f"🕐 <b>Timezone:</b> {result['timezone']}"
        )
        await update.message.reply_text(ip_text, parse_mode=ParseMode.HTML)


async def username_search_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle username search input."""
    if not update.message or not context.user_data.get("waiting_for_username"):
        return

    username = (update.message.text or "").strip()
    context.user_data["waiting_for_username"] = False

    if not UsernameSearchService.validate_username(username):
        await update.message.reply_text("⚠️ Noto'g'ri username format. Qaytadan urinib ko'ring.")
        return

    await update.message.reply_text("🔍 Username qidirilmoqda...")

    results = await UsernameSearchService.search(username)

    if "error" in results:
        await update.message.reply_text(f"⚠️ {results['error']}")
        return

    search_text = f"🔍 <b>Username: {username}</b>\n\n"
    for platform, data in results.items():
        status_emoji = "✅" if data["status"] == "found" else "❌"
        search_text += f"{status_emoji} {platform}: {data['url']}\n"

    await update.message.reply_text(search_text, parse_mode=ParseMode.HTML)


async def domain_lookup_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle domain lookup input."""
    if not update.message or not context.user_data.get("waiting_for_domain"):
        return

    domain = (update.message.text or "").strip()
    context.user_data["waiting_for_domain"] = False

    if not DomainLookupService.validate_domain(domain):
        await update.message.reply_text("⚠️ Noto'g'ri domen format. Qaytadan urinib ko'ring.")
        return

    await update.message.reply_text("🔍 Domen ma'lumotlari yuklanmoqda...")

    result = await DomainLookupService.lookup(domain)

    if "error" in result.get("whois", {}):
        await update.message.reply_text(f"⚠️ {result['whois']['error']}")
        return

    whois = result.get("whois", {})
    dns = result.get("dns", {})

    domain_text = (
        f"🌍 <b>Domain Lookup: {domain}</b>\n\n"
        f"📝 <b>WHOIS Ma'lumotlari</b>\n"
        f"🏢 <b>Registrar:</b> {whois.get('registrar', 'Noma\'lum')}\n"
        f"📅 <b>Registration Date:</b> {whois.get('registration_date', 'Noma\'lum')}\n"
        f"⏰ <b>Expiry Date:</b> {whois.get('expiry_date', 'Noma\'lum')}\n\n"
        f"🌐 <b>DNS Ma'lumotlari</b>\n"
        f"📡 <b>A Records:</b> {', '.join(dns.get('a_records', ['Noma\'lum']))}\n"
    )

    await update.message.reply_text(domain_text, parse_mode=ParseMode.HTML)


async def email_lookup_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle email lookup input."""
    if not update.message or not context.user_data.get("waiting_for_email"):
        return

    email = (update.message.text or "").strip()
    context.user_data["waiting_for_email"] = False

    if not EmailLookupService.validate_email(email):
        await update.message.reply_text("⚠️ Noto'g'ri email format. Qaytadan urinib ko'ring.")
        return

    await update.message.reply_text("🔍 Email ma'lumotlari yuklanmoqda...")

    result = EmailLookupService.lookup(email)

    if "error" in result:
        await update.message.reply_text(f"⚠️ {result['error']}")
        return

    mx = result.get("mx", {})
    spf = result.get("spf", {})
    dmarc = result.get("dmarc", {})

    email_text = (
        f"📧 <b>Email Lookup: {email}</b>\n\n"
        f"🌐 <b>Domen:</b> {result.get('domain', 'Noma\'lum')}\n\n"
        f"📡 <b>MX Records:</b>\n"
    )

    if mx.get("mx_records"):
        for record in mx["mx_records"][:3]:
            email_text += f"  • {record['exchange']} (Priority: {record['preference']})\n"
    else:
        email_text += "  • MX records topilmadi\n"

    email_text += f"\n🔒 <b>SPF:</b> {'✅ Bor' if spf.get('has_spf') else '❌ Yo\'q'}\n"
    email_text += f"🔒 <b>DMARC:</b> {'✅ Bor' if dmarc.get('has_dmarc') else '❌ Yo\'q'}\n"

    await update.message.reply_text(email_text, parse_mode=ParseMode.HTML)


async def hash_lookup_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle hash lookup input."""
    if not update.message or not context.user_data.get("waiting_for_hash"):
        return

    hash_string = (update.message.text or "").strip()
    context.user_data["waiting_for_hash"] = False

    hash_type = HashLookupService.detect_hash_type(hash_string)
    if not hash_type:
        await update.message.reply_text(
            "⚠️ Noto'g'ri hash format.\n\n"
            "MD5: 32 ta belgi\n"
            "SHA1: 40 ta belgi\n"
            "SHA256: 64 ta belgi"
        )
        return

    await update.message.reply_text("🔍 Hash tekshirilmoqda...")

    result = await HashLookupService.lookup(hash_string)

    if "error" in result:
        await update.message.reply_text(f"⚠️ {result['error']}")
        return

    hash_text = (
        f"🦠 <b>Hash Lookup</b>\n\n"
        f"🔢 <b>Hash:</b> {hash_string}\n"
        f"🏷️ <b>Turi:</b> {hash_type}\n\n"
        f"📊 <b>Ma'lumotlar Bazalari:</b>\n"
    )

    for db_result in result.get("databases", []):
        source = db_result.get("source", "Unknown")
        status = db_result.get("status", "unknown")
        status_emoji = "✅" if status == "found" else "❌" if status == "not_found" else "⚠️"
        hash_text += f"{status_emoji} {source}: {status}\n"

    await update.message.reply_text(hash_text, parse_mode=ParseMode.HTML)
