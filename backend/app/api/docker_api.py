from fastapi import APIRouter, Query
from app.core.config import get_settings
from app.core.pagination import paginate
router=APIRouter()
def is_live(): return not get_settings().demo_mode
@router.get("")
def d():
    if is_live(): return {"servers": [], "note": "no Docker host"}
    from app.services import demo_data
    return {"servers": demo_data.get_docker_servers()}
@router.get("/servers")
def servers(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live(): return paginate([], page, per_page)
    from app.services import demo_data
    return paginate(demo_data.get_docker_servers(), page, per_page)
@router.get("/containers")
def containers(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live(): return paginate([], page, per_page)
    from app.services import demo_data
    return paginate(demo_data.get_docker_containers(), page, per_page)
@router.get("/images")
def images(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    return paginate([], page, per_page)
@router.get("/volumes")
def vol(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    return paginate([], page, per_page)
