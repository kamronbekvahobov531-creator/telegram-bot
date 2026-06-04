from __future__ import annotations

import aiohttp
import re
from typing import Optional


async def check_ip(ip_address: str) -> dict:
    """Check IP address information using ip-api.com free API."""
    try:
        # Validate IP format
        if not re.match(r'^(\d{1,3}\.){3}\d{1,3}$', ip_address):
            return {"error": "Noto'g'ri IP format"}
        
        url = f"http://ip-api.com/json/{ip_address}"
        
        async with aiohttp.ClientSession() as session:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
                if response.status == 200:
                    data = await response.json()
                    if data.get("status") == "success":
                        return {
                            "country": data.get("country", "Noma'lum"),
                            "city": data.get("city", "Noma'lum"),
                            "isp": data.get("isp", "Noma'lum"),
                            "asn": data.get("as", "Noma'lum"),
                            "timezone": data.get("timezone", "Noma'lum"),
                        }
                    else:
                        return {"error": "IP topilmadi"}
                else:
                    return {"error": "API xatosi"}
    except Exception as e:
        return {"error": f"Xatolik: {str(e)}"}


async def check_username(username: str) -> dict:
    """Check username availability across popular platforms."""
    platforms = {
        "Instagram": f"https://www.instagram.com/{username}",
        "Twitter": f"https://twitter.com/{username}",
        "GitHub": f"https://github.com/{username}",
        "Reddit": f"https://www.reddit.com/user/{username}",
        "Telegram": f"https://t.me/{username}",
        "TikTok": f"https://www.tiktok.com/@{username}",
        "YouTube": f"https://www.youtube.com/@{username}",
    }
    
    results = {}
    
    async with aiohttp.ClientSession() as session:
        for platform, url in platforms.items():
            try:
                async with session.get(
                    url, 
                    timeout=aiohttp.ClientTimeout(total=5),
                    headers={"User-Agent": "Mozilla/5.0"}
                ) as response:
                    # Simple check - if status is 200, assume it exists
                    # This is a basic implementation
                    if response.status == 200:
                        results[platform] = {"status": "found", "url": url}
                    elif response.status == 404:
                        results[platform] = {"status": "not_found", "url": url}
                    else:
                        results[platform] = {"status": "unknown", "url": url}
            except Exception:
                results[platform] = {"status": "error", "url": url}
    
    return results


def validate_ip(ip_address: str) -> bool:
    """Validate IP address format."""
    pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
    if re.match(pattern, ip_address):
        parts = ip_address.split('.')
        return all(0 <= int(part) <= 255 for part in parts)
    return False


def validate_username(username: str) -> bool:
    """Validate username format."""
    # Basic username validation (alphanumeric, underscores, hyphens)
    pattern = r'^[a-zA-Z0-9_-]{3,30}$'
    return bool(re.match(pattern, username))
