from fastapi import APIRouter, Query
from app.services import demo_data
from app.core.config import get_settings
from app.core.pagination import paginate, cached
router = APIRouter()
settings=get_settings()
def is_live(): return not settings.demo_mode

@router.get("")
def infra():
    if is_live():
        return cached("infra_summary", lambda: __import__("app.services.live_do", fromlist=["get_all_summary"]).get_all_summary(), ttl=60)
    return {"droplets": len(demo_data.get_droplets()), "volumes": len(demo_data.get_volumes()), "lbs": len(demo_data.get_load_balancers())}

@router.get("/digitalocean")
def do():
    if is_live():
        return cached("do_summary", lambda: {"summary": __import__("app.services.live_do", fromlist=["get_all_summary"]).get_all_summary(), "cost_type":"actual","source":"live DO API"}, ttl=60)
    return {"summary": {"droplets":5, "k8s_clusters":3, "volumes":4, "load_balancers":3, "spaces":3, "registries":4},"cost":612,"cost_type":"actual"}

@router.get("/droplets")
def droplets(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live():
        data = cached("droplets", lambda: __import__("app.services.live_do", fromlist=["get_droplets"]).get_droplets(), ttl=45)
        return paginate(data, page, per_page) if isinstance(data, list) else data
    return paginate(demo_data.get_droplets(), page, per_page)

@router.get("/volumes")
def volumes(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live():
        data = cached("volumes", lambda: __import__("app.services.live_do", fromlist=["get_volumes"]).get_volumes(), ttl=45)
        return paginate(data, page, per_page) if isinstance(data, list) else data
    return paginate(demo_data.get_volumes(), page, per_page)

@router.get("/load-balancers")
def lbs(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live():
        data = cached("lbs", lambda: __import__("app.services.live_do", fromlist=["get_load_balancers"]).get_load_balancers(), ttl=45)
        return paginate(data, page, per_page) if isinstance(data, list) else data
    return paginate(demo_data.get_load_balancers(), page, per_page)

@router.get("/spaces")
def spaces(): 
    if is_live():
        return cached("spaces", lambda: __import__("app.services.live_do", fromlist=["get_spaces_buckets"]).get_spaces_buckets(), ttl=60)
    return demo_data.get_spaces()

@router.get("/registries")
def regs(): 
    if is_live():
        return cached("registry", lambda: __import__("app.services.live_do", fromlist=["get_registry"]).get_registry(), ttl=60)
    return demo_data.get_registries()
