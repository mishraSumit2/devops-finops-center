from fastapi import APIRouter, Query
from app.core.config import get_settings
from app.core.pagination import paginate
router=APIRouter()
def is_live(): return not get_settings().demo_mode
@router.get("")
def search(q: str = Query(..., min_length=1), page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live():
        from app.services.live_k8s import get_pods_live, get_deployments_live
        from app.services.live_do import get_droplets
        results=[]
        ql=q.lower()
        try:
            pods=get_pods_live()
            if isinstance(pods, list):
                for p in pods:
                    if ql in p["name"].lower(): results.append({"type":"pod","name":p["name"],"namespace":p["namespace"],"status":p["status"]})
            deps=get_deployments_live()
            if isinstance(deps, list):
                for d in deps:
                    if ql in d["name"].lower(): results.append({"type":"deployment","name":d["name"],"namespace":d["namespace"]})
            drops=get_droplets()
            if isinstance(drops, list):
                for d in drops:
                    if ql in d["name"].lower(): results.append({"type":"droplet","name":d["name"],"region":d["region"]})
        except: pass
        return paginate(results[:20], page, per_page)
    from app.services import demo_data
    ql=q.lower()
    results=[]
    for s in demo_data.get_services():
        if ql in s["name"].lower(): results.append({"type":"service","name":s["name"]})
    return paginate(results[:20], page, per_page)
