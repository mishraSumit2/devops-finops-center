from fastapi import APIRouter, Query
from app.core.config import get_settings
from app.core.pagination import paginate, cached
router=APIRouter()
def is_live(): return not get_settings().demo_mode
@router.get("")
def opt(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live():
        data = cached("opt_live", lambda: __import__("app.services.live_do", fromlist=["get_volumes"]).get_volumes(), ttl=45)
        recs=[]
        if isinstance(data, list):
            for v in data:
                if v.get("status")=="detached":
                    recs.append({"id": len(recs)+1, "title":"Detached Block Storage", "resource": v["name"]+f" {v['size_gb']}GB", "type":"Idle Resources", "severity":"high", "monthly_saving": v.get("monthly_cost",0), "annual_saving": round(v.get("monthly_cost",0)*12,2), "recommendation": "Delete after snapshot"})
        return paginate(recs, page, per_page) if recs else paginate([], page, per_page)
    from app.services import demo_data
    return paginate(demo_data.get_optimization(), page, per_page)
@router.get("/recommendations")
def rec(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)): return opt(page, per_page)
@router.get("/savings")
def savings():
    data=opt(1,100)
    items=data.get("items",[]) if isinstance(data, dict) else []
    total=sum(r.get("monthly_saving",0) for r in items)
    return {"monthly": round(total,2), "annual": round(total*12,2), "count": len(items)}
