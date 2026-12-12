from fastapi import APIRouter, Query
from app.services import demo_data
from app.core.config import get_settings
from app.core.pagination import paginate, cached
try:
    from app.services.live_k8s import get_clusters_live, get_nodes_live, get_pods_live, get_deployments_live
    HAS_LIVE=True
except: HAS_LIVE=False
router = APIRouter()
settings=get_settings()
def is_live(): return not settings.demo_mode and HAS_LIVE

@router.get("")
def k():
    if is_live():
        return cached("k8s_clusters", lambda: {"clusters": get_clusters_live(), "source": "live kubeconfig"}, ttl=30)
    return {"clusters": demo_data.get_k8s_clusters()}

@router.get("/clusters")
def clusters():
    if is_live():
        return cached("k8s_clusters2", get_clusters_live, ttl=30)
    return demo_data.get_k8s_clusters()

@router.get("/nodes")
def nodes(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live():
        data = cached("k8s_nodes", get_nodes_live, ttl=30)
        return paginate(data, page, per_page) if isinstance(data, list) else data
    return paginate(demo_data.get_k8s_nodes(), page, per_page)

@router.get("/pods")
def pods(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100), namespace: str = Query(None)):
    if is_live():
        data = cached("k8s_pods", get_pods_live, ttl=20)
        if isinstance(data, list) and namespace:
            data = [p for p in data if p.get("namespace")==namespace]
        return paginate(data, page, per_page) if isinstance(data, list) else data
    return paginate(demo_data.get_k8s_pods(), page, per_page)

@router.get("/deployments")
def deps(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live():
        data = cached("k8s_deps", get_deployments_live, ttl=30)
        return paginate(data, page, per_page) if isinstance(data, list) else data
    return paginate([{"name":"apisix","namespace":"prod","replicas":2,"available":2,"status":"healthy"}], page, per_page)

@router.get("/statefulsets")
def sts(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    return paginate([{"name":"kafka","replicas":1},{"name":"postgres","replicas":1}], page, per_page)
@router.get("/pvcs")
def pvcs(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    return paginate([{"name":"pg-data","status":"Bound","size":"100Gi"}], page, per_page)
@router.get("/jobs")
def jobs(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    return paginate([{"name":"geoserver-migrate","status":"Completed"}], page, per_page)
