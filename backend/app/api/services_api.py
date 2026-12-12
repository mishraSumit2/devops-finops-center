from fastapi import APIRouter, HTTPException, Query
from app.core.config import get_settings
from app.core.pagination import paginate, cached
router = APIRouter()
def is_live(): return not get_settings().demo_mode
@router.get("")
def list_services(env: str = Query(None), status: str = Query(None), search: str = Query(None), page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live():
        data = cached("services_live", lambda: __import__("app.services.live_k8s", fromlist=["get_deployments_live"]).get_deployments_live(), ttl=30)
        if isinstance(data, list):
            services=[{"id": i+1, "name": d.get("name"), "environment": d.get("namespace"), "type":"Deployment", "version":"live", "status": d.get("status"), "cpu":0, "memory":0} for i,d in enumerate(data)]
            if env: services=[s for s in services if s["environment"]==env]
            if status: services=[s for s in services if s["status"]==status]
            if search: services=[s for s in services if search.lower() in s["name"].lower()]
            return paginate(services, page, per_page)
    from app.services import demo_data
    services = demo_data.get_services()
    if env: services=[s for s in services if s["environment"]==env]
    if status: services=[s for s in services if s["status"]==status]
    if search: services=[s for s in services if search.lower() in s["name"].lower()]
    return paginate(services, page, per_page)
@router.get("/{service_id}")
def get_service(service_id: int):
    from app.services import demo_data
    for s in demo_data.get_services():
        if s["id"]==service_id: return s
    raise HTTPException(404, "Service not found")
@router.get("/{service_id}/dependencies")
def deps(service_id: int):
    return {"service_id": service_id, "graph": {"nodes": [{"id":"lb","label":"Load Balancer"}], "edges": []}}
