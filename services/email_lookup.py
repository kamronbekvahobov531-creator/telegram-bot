from __future__ import annotations

import re
import socket
import dns.resolver
from typing import Optional


class EmailLookupService:
    """Real email lookup service using DNS MX records."""
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def extract_domain(email: str) -> Optional[str]:
        """Extract domain from email address."""
        if "@" in email:
            return email.split("@")[1].lower()
        return None
    
    @staticmethod
    def get_mx_records(domain: str) -> dict:
        """
        Get MX records for domain using DNS.
        
        Returns:
            dict with MX records
        """
        try:
            resolver = dns.resolver.Resolver()
            resolver.timeout = 5
            resolver.lifetime = 5
            
            mx_records = resolver.resolve(domain, 'MX')
            
            records = []
            for mx in mx_records:
                records.append({
                    "exchange": str(mx.exchange).rstrip('.'),
                    "preference": mx.preference,
                })
            
            # Sort by preference
            records.sort(key=lambda x: x["preference"])
            
            return {
                "domain": domain,
                "mx_records": records[:10],  # Limit to first 10
                "has_mx": len(records) > 0,
            }
        except dns.resolver.NoAnswer:
            return {
                "domain": domain,
                "mx_records": [],
                "has_mx": False,
                "error": "No MX records found",
            }
        except dns.resolver.NXDOMAIN:
            return {
                "domain": domain,
                "mx_records": [],
                "has_mx": False,
                "error": "Domain does not exist",
            }
        except dns.resolver.Timeout:
            return {
                "domain": domain,
                "mx_records": [],
                "has_mx": False,
                "error": "DNS query timeout",
            }
        except Exception as e:
            return {
                "domain": domain,
                "mx_records": [],
                "has_mx": False,
                "error": f"DNS lookup error: {str(e)}",
            }
    
    @staticmethod
    def get_spf_record(domain: str) -> dict:
        """
        Get SPF record for domain.
        """
        try:
            resolver = dns.resolver.Resolver()
            resolver.timeout = 5
            resolver.lifetime = 5
            
            txt_records = resolver.resolve(domain, 'TXT')
            
            for txt in txt_records:
                record = str(txt).strip('"')
                if record.startswith("v=spf1"):
                    return {
                        "domain": domain,
                        "spf_record": record,
                        "has_spf": True,
                    }
            
            return {
                "domain": domain,
                "spf_record": None,
                "has_spf": False,
            }
        except Exception:
            return {
                "domain": domain,
                "spf_record": None,
                "has_spf": False,
            }
    
    @staticmethod
    def get_dmarc_record(domain: str) -> dict:
        """
        Get DMARC record for domain.
        """
        try:
            resolver = dns.resolver.Resolver()
            resolver.timeout = 5
            resolver.lifetime = 5
            
            dmarc_domain = f"_dmarc.{domain}"
            txt_records = resolver.resolve(dmarc_domain, 'TXT')
            
            for txt in txt_records:
                record = str(txt).strip('"')
                if record.startswith("v=DMARC1"):
                    return {
                        "domain": domain,
                        "dmarc_record": record,
                        "has_dmarc": True,
                    }
            
            return {
                "domain": domain,
                "dmarc_record": None,
                "has_dmarc": False,
            }
        except Exception:
            return {
                "domain": domain,
                "dmarc_record": None,
                "has_dmarc": False,
            }
    
    @staticmethod
    def lookup(email: str) -> dict:
        """
        Complete email lookup including MX, SPF, and DMARC records.
        """
        if not EmailLookupService.validate_email(email):
            return {"error": "Invalid email format"}
        
        domain = EmailLookupService.extract_domain(email)
        if not domain:
            return {"error": "Could not extract domain from email"}
        
        mx_info = EmailLookupService.get_mx_records(domain)
        spf_info = EmailLookupService.get_spf_record(domain)
        dmarc_info = EmailLookupService.get_dmarc_record(domain)
        
        return {
            "email": email,
            "domain": domain,
            "mx": mx_info,
            "spf": spf_info,
            "dmarc": dmarc_info,
        }
