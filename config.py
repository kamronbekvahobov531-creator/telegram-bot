from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    token: str
    admin_id: int
    channel_url: str = "https://t.me/DARKRrot"


def load_settings() -> Settings:
    load_dotenv()

    token = os.getenv("TOKEN")
    admin_id_raw = os.getenv("ADMIN_ID")
    channel_url = os.getenv("CHANNEL_URL", "https://t.me/DARKRrot")

    if not token:
        raise RuntimeError("TOKEN is missing in .env")
    if not admin_id_raw:
        raise RuntimeError("ADMIN_ID is missing in .env")

    try:
        admin_id = int(admin_id_raw)
    except ValueError as e:
        raise RuntimeError("ADMIN_ID must be an integer") from e

    return Settings(token=token, admin_id=admin_id, channel_url=channel_url)

