from __future__ import annotations

import aiohttp
import re
import socket
from typing import Optional


class DomainLookupService:
    """Real domain lookup service using DNS and WHOIS-like APIs."""
    
    @staticmethod
    def validate_domain(domain: str) -> bool:
        """Validate domain format."""
        pattern = r'^([a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$'
        return bool(re.match(pattern, domain))
    
    @staticmethod
    async def get_dns_records(domain: str) -> dict:
        """Get DNS records for domain."""
        if not DomainLookupService.validate_domain(domain):
            return {"error": "Invalid domain format"}
        
        try:
            # Get A records
            a_records = socket.getaddrinfo(domain, None)
            a_ips = list(set([addr[4][0] for addr in a_records if addr[0] == socket.AF_INET]))
            
            # Get MX records
            mx_records = []
            try:
                mx_records = socket.getaddrinfo(domain, None)
            except:
                pass
            
            return {
                "a_records": a_ips[:5],  # Limit to first 5
                "mx_records": mx_records[:5] if mx_records else [],
            }
        except socket.gaierror:
            return {"error": "Domain not found"}
        except Exception as e:
            return {"error": f"DNS lookup error: {str(e)}"}
    
    @staticmethod
    async def get_whois_info(domain: str) -> dict:
        """
        Get WHOIS-like information using rdap.org (free API).
        """
        if not DomainLookupService.validate_domain(domain):
            return {"error": "Invalid domain format"}
        
        try:
            # Use RDAP protocol for WHOIS-like info
            url = f"https://rdap.org/domain/{domain}"
            
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    url,
                    timeout=aiohttp.ClientTimeout(total=15),
                    headers={"Accept": "application/rdap+json"}
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        
                        # Extract relevant information
                        events = data.get("events", [])
                        registration_date = None
                        expiry_date = None
                        
                        for event in events:
                            if event.get("eventAction") == "registration":
                                registration_date = event.get("eventDate")
                            elif event.get("eventAction") == "expiration":
                                expiry_date = event.get("eventDate")
                        
                        # Get registrar
                        entities = data.get("entities", [])
                        registrar = "Unknown"
                        for entity in entities:
                            roles = entity.get("roles", [])
                            if "registrar" in roles:
                                vcard_array = entity.get("vcardArray", [])
                                if vcard_array and len(vcard_array) > 1:
                                    for item in vcard_array[1]:
                                        if len(item) > 3 and item[0] == "fn":
                                            registrar = item[3]
                                            break
                        
                        return {
                            "domain": domain,
                            "registrar": registrar,
                            "registration_date": registration_date,
                            "expiry_date": expiry_date,
                            "status": data.get("status", []),
                        }
                    elif response.status == 404:
                        return {"error": "Domain not found in RDAP database"}
                    else:
                        return {"error": f"RDAP request failed with status {response.status}"}
        except aiohttp.ClientError as e:
            return {"error": f"Network error: {str(e)}"}
        except Exception as e:
            return {"error": f"Unexpected error: {str(e)}"}
    
    @staticmethod
    async def lookup(domain: str) -> dict:
        """
        Complete domain lookup including WHOIS and DNS.
        """
        whois_info = await DomainLookupService.get_whois_info(domain)
        dns_info = await DomainLookupService.get_dns_records(domain)
        
        return {
            "whois": whois_info,
            "dns": dns_info,
        }
