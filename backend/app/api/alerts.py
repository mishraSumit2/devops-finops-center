from fastapi import APIRouter, Query
from app.core.config import get_settings
from app.core.pagination import paginate, cached
router=APIRouter()
def is_live(): return not get_settings().demo_mode
@router.get("")
def alerts(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live():
        def gen():
            from app.services.live_k8s import get_pods_live
            pods=get_pods_live()
            alerts=[]
            if isinstance(pods, list):
                for p in pods:
                    if p.get("status") not in ["Running","Succeeded","Completed"]:
                        alerts.append({"id": len(alerts)+1, "title": f"Pod {p['status']}", "severity": "warning", "type":"kubernetes", "message": f"{p['name']} in {p['namespace']} is {p['status']}", "created_at": "2026-09-07T00:00:00Z", "resolved": False})
                    if p.get("restarts",0) > 100:
                        alerts.append({"id": len(alerts)+1, "title": "High restarts", "severity":"warning", "type":"kubernetes", "message": f"{p['name']} restarts {p['restarts']}", "created_at": "2026-09-07T00:00:00Z", "resolved": False})
            if not alerts:
                alerts.append({"id":1, "title":"No critical alerts", "severity":"info", "type":"system", "message":"Live: all pods healthy", "created_at": "2026-09-07T00:00:00Z", "resolved": False})
            return alerts
        data=cached("alerts_live", gen, ttl=30)
        return paginate(data, page, per_page)
    from app.services import demo_data
    return paginate(demo_data.get_alerts(), page, per_page)
