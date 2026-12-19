"""Redis cache for deterministic local lesson search.

REDIS_API_KEY represents a provider-issued *data-access* token accepted as a
Redis AUTH password, not a Redis Cloud management REST API key.
"""
import hashlib
import json
import os
from urllib.parse import urlsplit, urlunsplit

import redis
from farming import search_lessons

TTL_SECONDS = 3600
CACHE_VERSION = "v1"


def _redis_url():
    """Build a TLS URL without exposing passwords to logs or users."""
    url = os.getenv("REDIS_URL", "").strip()
    if not url:
        return None
    parts = urlsplit(url)
    if parts.scheme not in {"rediss", "redis"}:
        raise ValueError("REDIS_URL must start with rediss:// (recommended) or redis://")
    if parts.scheme == "redis" and os.getenv("ALLOW_INSECURE_REDIS") != "1":
        raise ValueError("Redis TLS required: use rediss://")
    return url


def _connect():
    url = _redis_url()
    if not url:
        return None
    # API key is used ONLY when the Redis data-plane provider supports it as AUTH.
    token = os.getenv("REDIS_API_KEY") or os.getenv("REDIS_PASSWORD")
    client = redis.Redis.from_url(
        url, password=token if token else None,
        decode_responses=True, socket_connect_timeout=2,
        socket_timeout=2, health_check_interval=30,
    ) if token else redis.Redis.from_url(
        url, decode_responses=True, socket_connect_timeout=2,
        socket_timeout=2, health_check_interval=30,
    )
    return client


def cache_health():
    if not os.getenv("REDIS_URL"):
        return False, "Configure REDIS_URL to enable cloud caching."
    try:
        c = _connect()
        c.ping()
        return True, "Connected"
    except (redis.RedisError, ValueError, OSError):
        return False, "Redis unavailable; using the lesson library directly."


def cached_search(query):
    clean = " ".join(query.casefold().split())[:160]
    key = "growwise:search:" + CACHE_VERSION + ":" + hashlib.sha256(clean.encode()).hexdigest()
    client = None
    try:
        client = _connect()
        if client:
            raw = client.get(key)
            if raw is not None:
                ids = json.loads(raw)
                from farming import LESSONS
                by_id = {item["id"]: item for item in LESSONS}
                return [by_id[i] for i in ids if i in by_id], "Redis cache hit"
    except (redis.RedisError, ValueError, json.JSONDecodeError, OSError):
        client = None

    results = search_lessons(clean)
    if client:
        try:
            client.setex(key, TTL_SECONDS, json.dumps([item["id"] for item in results]))
            return results, "Fresh search · cached in Redis"
        except (redis.RedisError, OSError):
            pass
    return results, "Fresh search · cache offline"
