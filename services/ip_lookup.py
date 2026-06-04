from __future__ import annotations

import aiohttp
import re
from typing import Optional


class IPLookupService:
    """Real IP geolocation service using ip-api.com free API."""
    
    BASE_URL = "http://ip-api.com/json/"
    
    @staticmethod
    def validate_ip(ip_address: str) -> bool:
        """Validate IP address format."""
        pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
        if re.match(pattern, ip_address):
            parts = ip_address.split('.')
            return all(0 <= int(part) <= 255 for part in parts)
        return False
    
    @staticmethod
    async def lookup(ip_address: str) -> dict:
        """
        Lookup IP address information.
        
        Returns:
            dict with country, city, region, isp, asn, timezone
        """
        if not IPLookupService.validate_ip(ip_address):
            return {"error": "Invalid IP address format"}
        
        try:
            url = f"{IPLookupService.BASE_URL}{ip_address}"
            
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    url, 
                    timeout=aiohttp.ClientTimeout(total=10)
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        if data.get("status") == "success":
                            return {
                                "country": data.get("country", "Unknown"),
                                "country_code": data.get("countryCode", "Unknown"),
                                "city": data.get("city", "Unknown"),
                                "region": data.get("regionName", "Unknown"),
                                "isp": data.get("isp", "Unknown"),
                                "asn": data.get("as", "Unknown"),
                                "timezone": data.get("timezone", "Unknown"),
                                "lat": data.get("lat", "Unknown"),
                                "lon": data.get("lon", "Unknown"),
                            }
                        else:
                            return {"error": "IP address not found"}
                    else:
                        return {"error": "API request failed"}
        except aiohttp.ClientError as e:
            return {"error": f"Network error: {str(e)}"}
        except Exception as e:
            return {"error": f"Unexpected error: {str(e)}"}
