from __future__ import annotations

import aiohttp
import hashlib
import re
from typing import Optional


class HashLookupService:
    """Real hash lookup service using VirusTotal and other public APIs."""
    
    @staticmethod
    def detect_hash_type(hash_string: str) -> Optional[str]:
        """Detect hash type based on length and format."""
        hash_string = hash_string.strip().lower()
        
        # MD5: 32 characters, hexadecimal
        if re.match(r'^[a-f0-9]{32}$', hash_string):
            return "MD5"
        
        # SHA1: 40 characters, hexadecimal
        if re.match(r'^[a-f0-9]{40}$', hash_string):
            return "SHA1"
        
        # SHA256: 64 characters, hexadecimal
        if re.match(r'^[a-f0-9]{64}$', hash_string):
            return "SHA256"
        
        # SHA512: 128 characters, hexadecimal
        if re.match(r'^[a-f0-9]{128}$', hash_string):
            return "SHA512"
        
        return None
    
    @staticmethod
    def generate_hash(content: str, hash_type: str) -> str:
        """Generate hash from content."""
        if hash_type == "MD5":
            return hashlib.md5(content.encode()).hexdigest()
        elif hash_type == "SHA1":
            return hashlib.sha1(content.encode()).hexdigest()
        elif hash_type == "SHA256":
            return hashlib.sha256(content.encode()).hexdigest()
        elif hash_type == "SHA512":
            return hashlib.sha512(content.encode()).hexdigest()
        return ""
    
    @staticmethod
    async def lookup_virustotal(hash_string: str, api_key: Optional[str] = None) -> dict:
        """
        Lookup hash in VirusTotal database.
        
        Note: Requires API key for full functionality.
        Without API key, limited to public API.
        """
        if not api_key:
            return {
                "source": "VirusTotal",
                "status": "no_api_key",
                "message": "VirusTotal API key required for hash lookup",
            }
        
        try:
            url = f"https://www.virustotal.com/api/v3/files/{hash_string}"
            
            headers = {
                "x-apikey": api_key,
                "accept": "application/json",
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    url,
                    headers=headers,
                    timeout=aiohttp.ClientTimeout(total=10)
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        attributes = data.get("data", {}).get("attributes", {})
                        
                        last_analysis_stats = attributes.get("last_analysis_stats", {})
                        malicious = last_analysis_stats.get("malicious", 0)
                        suspicious = last_analysis_stats.get("suspicious", 0)
                        
                        return {
                            "source": "VirusTotal",
                            "status": "found",
                            "hash": hash_string,
                            "malicious": malicious,
                            "suspicious": suspicious,
                            "last_analysis": last_analysis_stats,
                        }
                    elif response.status == 404:
                        return {
                            "source": "VirusTotal",
                            "status": "not_found",
                            "message": "Hash not found in VirusTotal database",
                        }
                    else:
                        return {
                            "source": "VirusTotal",
                            "status": "error",
                            "message": f"API error: {response.status}",
                        }
        except aiohttp.ClientError as e:
            return {
                "source": "VirusTotal",
                "status": "error",
                "message": f"Network error: {str(e)}",
            }
        except Exception as e:
            return {
                "source": "VirusTotal",
                "status": "error",
                "message": f"Unexpected error: {str(e)}",
            }
    
    @staticmethod
    async def lookup_hashset(hash_string: str) -> dict:
        """
        Lookup hash in public hash databases (HashSets.io).
        """
        try:
            url = f"https://hashsets.cymru.com/v2/{hash_string}"
            
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    url,
                    timeout=aiohttp.ClientTimeout(total=10)
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        return {
                            "source": "HashSets",
                            "status": "found",
                            "hash": hash_string,
                            "data": data,
                        }
                    elif response.status == 404:
                        return {
                            "source": "HashSets",
                            "status": "not_found",
                            "message": "Hash not found in HashSets database",
                        }
                    else:
                        return {
                            "source": "HashSets",
                            "status": "error",
                            "message": f"API error: {response.status}",
                        }
        except Exception as e:
            return {
                "source": "HashSets",
                "status": "error",
                "message": f"Error: {str(e)}",
            }
    
    @staticmethod
    async def lookup(hash_string: str, vt_api_key: Optional[str] = None) -> dict:
        """
        Complete hash lookup across multiple databases.
        """
        hash_type = HashLookupService.detect_hash_type(hash_string)
        
        if not hash_type:
            return {
                "error": "Invalid hash format. Supported: MD5 (32 chars), SHA1 (40 chars), SHA256 (64 chars)",
            }
        
        results = {
            "hash": hash_string,
            "type": hash_type,
            "databases": [],
        }
        
        # Lookup in VirusTotal if API key provided
        if vt_api_key:
            vt_result = await HashLookupService.lookup_virustotal(hash_string, vt_api_key)
            results["databases"].append(vt_result)
        
        # Lookup in HashSets
        hs_result = await HashLookupService.lookup_hashset(hash_string)
        results["databases"].append(hs_result)
        
        return results
