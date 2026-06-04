from __future__ import annotations

import logging

from telegram import Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    ConversationHandler,
    MessageHandler,
    filters,
)

from config import load_settings
from database import init_db
from handlers import (
    broadcast_cancel_handler,
    broadcast_command,
    broadcast_message_handler,
    callback_handler,
    course_add_command,
    course_cancel_handler,
    course_category_handler,
    course_description_handler,
    course_title_handler,
    domain_lookup_handler,
    email_lookup_handler,
    hash_lookup_handler,
    help_command,
    ip_check_handler,
    menu_handler,
    news_add_command,
    news_cancel_handler,
    news_content_handler,
    news_title_handler,
    start_command,
    stats_command,
    statistika_command,
    username_search_handler,
    users_command,
)


def setup_logging() -> None:
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    )

    # Console handler
    sh = logging.StreamHandler()
    sh.setFormatter(formatter)
    logger.addHandler(sh)

    # File handler
    fh = logging.FileHandler("logs/error.log", encoding="utf-8")
    fh.setFormatter(formatter)
    logger.addHandler(fh)


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logging.exception("Unhandled exception", exc_info=context.error)


def build_app() -> Application:
    settings = load_settings()

    application = Application.builder().token(settings.token).build()
    application.bot_data["settings"] = settings

    # Command handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("stats", stats_command))
    application.add_handler(CommandHandler("statistika", statistika_command))
    application.add_handler(CommandHandler("users", users_command))

    # News adding conversation
    news_conv_handler = ConversationHandler(
        entry_points=[CommandHandler("news_add", news_add_command)],
        states={
            2: [MessageHandler(filters.TEXT & ~filters.COMMAND, news_title_handler)],
            3: [MessageHandler(filters.TEXT & ~filters.COMMAND, news_content_handler)],
        },
        fallbacks=[CommandHandler("cancel", news_cancel_handler)],
    )
    application.add_handler(news_conv_handler)

    # Course adding conversation
    course_conv_handler = ConversationHandler(
        entry_points=[CommandHandler("course_add", course_add_command)],
        states={
            3: [MessageHandler(filters.TEXT & ~filters.COMMAND, course_title_handler)],
            4: [MessageHandler(filters.TEXT & ~filters.COMMAND, course_description_handler)],
            5: [MessageHandler(filters.TEXT & ~filters.COMMAND, course_category_handler)],
        },
        fallbacks=[CommandHandler("cancel", course_cancel_handler)],
    )
    application.add_handler(course_conv_handler)

    # Broadcast conversation
    broadcast_conv_handler = ConversationHandler(
        entry_points=[CommandHandler("broadcast", broadcast_command)],
        states={
            1: [MessageHandler(filters.TEXT & ~filters.COMMAND, broadcast_message_handler)],
        },
        fallbacks=[CommandHandler("cancel", broadcast_cancel_handler)],
    )
    application.add_handler(broadcast_conv_handler)

    # Callback query handler
    application.add_handler(CallbackQueryHandler(callback_handler))

    # Menu button handler
    application.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            menu_handler,
        )
    )

    # IP check handler
    application.add_handler(
        MessageHandler(
            filters.Regex(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$'),
            ip_check_handler,
        )
    )

    # Domain lookup handler
    application.add_handler(
        MessageHandler(
            filters.Regex(r'^([a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$'),
            domain_lookup_handler,
        )
    )

    # Email lookup handler
    application.add_handler(
        MessageHandler(
            filters.Regex(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'),
            email_lookup_handler,
        )
    )

    # Hash lookup handler (32, 40, or 64 hex characters)
    application.add_handler(
        MessageHandler(
            filters.Regex(r'^[a-fA-F0-9]{32}$|^[a-fA-F0-9]{40}$|^[a-fA-F0-9]{64}$'),
            hash_lookup_handler,
        )
    )

    # Username search handler (catch-all for other text when waiting for username)
    application.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            username_search_handler,
        )
    )

    # Error handler
    application.add_error_handler(error_handler)

    return application


def main() -> None:
    setup_logging()
    init_db()

    app = build_app()
    app.run_polling()


if __name__ == "__main__":
    main()

