# GrowWise 🌱

A beginner-friendly Streamlit farming education app with a searchable lesson library, beautiful offline images, a practical starter checklist, and optional Redis Cloud search caching.

## Run locally

```bash
python -m venv .venv
# activate .venv using your operating system's instructions
pip install -r requirements.txt
streamlit run app.py
```

Works without Redis: search computes locally and the user sees a cache-offline indicator.

## Set up Redis caching

1. Create a Redis Cloud database or another hosted Redis data instance.
2. Obtain its **TLS data endpoint**, username if needed, and **database authentication secret**.
3. Set environment variables on your Streamlit server, or use Streamlit Cloud app secrets with the same names:
   - `REDIS_URL=rediss://default@HOST:PORT/0`
   - `REDIS_API_KEY=YOUR_TOKEN` **ONLY if your data provider accepts that token as the Redis AUTH password**.
   - Otherwise set `REDIS_PASSWORD=YOUR_REDIS_DATABASE_PASSWORD`, without `REDIS_API_KEY`.
4. Restart your app. The sidebar displays connection status.

**Important distinction:** Redis Cloud's *management REST API keys* (`x-api-key` and `x-api-secret-key`) are **not** Redis database connection credentials. They cannot be used to authenticate `redis-py` commands. Redis Cloud storage normally uses a database password and optional ACL username. If by “API key” you mean the Redis Cloud management API key, first obtain the separate database credential. Both are secrets and should remain server-side. See [Redis API key docs](https://redis.io/docs/latest/operate/rc/api/get-started/manage-api-keys/).

For production, use TLS, a least-privilege Redis user, short network allowlists, rotating secrets, and a managed secret store. Never put secrets into Git. Redis caches only public lesson **IDs**, not user questions; keys use SHA-256 of normalized queries. Cache TTL is 1 hour. Search is local keyword matching, not live web Q&A.

## Project files
- `app.py`: Streamlit UI
- `farming.py`: curated lessons and search
- `cache.py`: Redis storage and fallback
- `assets/`: generated photos
- `tests/test_search.py`: small unit tests

## Note
Farming recommendations are introductory and must be tailored to local climate, soils and crops.

Visual in this file was generated with Microsoft Copilot.
