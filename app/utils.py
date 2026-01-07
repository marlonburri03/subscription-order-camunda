"""
Helper utilities for HTTP requests and idempotency
"""
import hashlib
import logging
from datetime import datetime, timedelta
from typing import Any, Dict, Optional
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

logger = logging.getLogger(__name__)


def create_session_with_retry(max_retries: int = 3) -> requests.Session:
    """Create requests session with automatic retry logic"""
    session = requests.Session()
    retry_strategy = Retry(
        total=max_retries,
        backoff_factor=1,  # 1s, 2s, 4s
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["POST", "GET", "PUT", "DELETE"]
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session


class IdempotencyCache:
    """Simple in-memory idempotency cache (for single instance use)"""
    
    def __init__(self):
        self._cache: Dict[str, Dict[str, Any]] = {}
    
    @staticmethod
    def generate_key(data: Dict) -> str:
        """Generate idempotency key from request data"""
        key_string = f"{data.get('responsible')}:{data.get('responsibleEmail')}:{datetime.now().strftime('%Y-%m-%d')}"
        return hashlib.sha256(key_string.encode()).hexdigest()
    
    def get(self, key: str) -> Optional[Any]:
        """Get cached response"""
        if key in self._cache:
            cached = self._cache[key]
            if datetime.now() < cached["expires_at"]:
                logger.info(f"Returning cached response for key: {key}")
                return cached["response"]
            else:
                del self._cache[key]
        return None
    
    def set(self, key: str, response: Any, ttl_seconds: int = 3600):
        """Cache response with TTL"""
        self._cache[key] = {
            "response": response,
            "expires_at": datetime.now() + timedelta(seconds=ttl_seconds)
        }
    
    def clear_expired(self):
        """Clean up expired entries"""
        expired_keys = [
            key for key, value in self._cache.items()
            if datetime.now() > value["expires_at"]
        ]
        for key in expired_keys:
            del self._cache[key]
