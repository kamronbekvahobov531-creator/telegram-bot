from __future__ import annotations

import aiohttp
import re
from typing import Dict


class UsernameSearchService:
    """Real username search across multiple platforms."""
    
    PLATFORMS = {
        "Telegram": {
            "url_template": "https://t.me/{}",
            "check_method": "status_code",
            "valid_status": [200, 302],
        },
        "GitHub": {
            "url_template": "https://github.com/{}",
            "check_method": "status_code",
            "valid_status": [200],
        },
        "Reddit": {
            "url_template": "https://www.reddit.com/user/{}",
            "check_method": "status_code",
            "valid_status": [200],
        },
        "Pinterest": {
            "url_template": "https://www.pinterest.com/{}",
            "check_method": "status_code",
            "valid_status": [200, 301, 302],
        },
        "TikTok": {
            "url_template": "https://www.tiktok.com/@{}",
            "check_method": "status_code",
            "valid_status": [200],
        },
        "Instagram": {
            "url_template": "https://www.instagram.com/{}/",
            "check_method": "status_code",
            "valid_status": [200, 301, 302],
        },
    }
    
    @staticmethod
    def validate_username(username: str) -> bool:
        """Validate username format."""
        # Basic username validation (alphanumeric, underscores, hyphens)
        pattern = r'^[a-zA-Z0-9_-]{3,30}$'
        return bool(re.match(pattern, username))
    
    @staticmethod
    async def search(username: str) -> Dict[str, Dict]:
        """
        Search username across multiple platforms.
        
        Returns:
            dict with platform results
        """
        if not UsernameSearchService.validate_username(username):
            return {"error": "Invalid username format"}
        
        results = {}
        
        async with aiohttp.ClientSession() as session:
            for platform, config in UsernameSearchService.PLATFORMS.items():
                try:
                    url = config["url_template"].format(username)
                    
                    async with session.get(
                        url,
                        timeout=aiohttp.ClientTimeout(total=5),
                        headers={
                            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                        }
                    ) as response:
                        status = response.status
                        check_method = config["check_method"]
                        
                        if check_method == "status_code":
                            is_found = status in config["valid_status"]
                            results[platform] = {
                                "status": "found" if is_found else "not_found",
                                "url": url,
                                "status_code": status,
                            }
                except aiohttp.ClientError:
                    results[platform] = {
                        "status": "error",
                        "url": config["url_template"].format(username),
                    }
                except Exception:
                    results[platform] = {
                        "status": "error",
                        "url": config["url_template"].format(username),
                    }
        
        return results
