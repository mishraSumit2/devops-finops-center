from math import ceil
def paginate(items, page: int = 1, per_page: int = 20):
    if not isinstance(items, list):
        return items
    total = len(items)
    per_page = max(1, min(per_page, 100))
    page = max(1, page)
    start = (page-1)*per_page
    end = start + per_page
    return {
        "items": items[start:end],
        "total": total,
        "page": page,
        "per_page": per_page,
        "pages": ceil(total/per_page) if per_page else 1
    }
# Simple in-memory cache with TTL
_cache = {}
import time
def cached(key, fn, ttl=60):
    now = time.time()
    if key in _cache:
        val, exp = _cache[key]
        if now < exp:
            return val
    val = fn()
    _cache[key] = (val, now+ttl)
    return val
