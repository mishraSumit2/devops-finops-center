from fastapi import APIRouter, Query
from app.services import demo_data
from app.core.config import get_settings
from app.core.pagination import paginate, cached
router = APIRouter()
settings=get_settings()
def is_live(): return not settings.demo_mode

@router.get("")
def gh():
    if is_live():
        return cached("gh_summary", lambda: __import__("app.services.live_github", fromlist=["get_actions_summary"]).get_actions_summary(), ttl=60)
    return demo_data.get_github_actions()

@router.get("/actions")
def actions():
    if is_live():
        return cached("gh_actions", lambda: __import__("app.services.live_github", fromlist=["get_actions_summary"]).get_actions_summary(), ttl=60)
    return demo_data.get_github_actions()

@router.get("/workflows")
def workflows(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live():
        data = cached("gh_workflows", lambda: __import__("app.services.live_github", fromlist=["get_workflows_live"]).get_workflows_live(), ttl=45)
        return paginate(data, page, per_page) if isinstance(data, list) else data
    return paginate(demo_data.get_workflows(), page, per_page)

@router.get("/artifacts")
def artifacts(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live():
        data = cached("gh_artifacts", lambda: __import__("app.services.live_github", fromlist=["get_artifacts_live"]).get_artifacts_live(), ttl=45)
        return paginate(data, page, per_page) if isinstance(data, list) else data
    return paginate(demo_data.get_artifacts(), page, per_page)

@router.get("/packages")
def packages(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100)):
    if is_live():
        data = cached("gh_packages", lambda: __import__("app.services.live_github", fromlist=["get_packages_for_org"]).get_packages_for_org(), ttl=45)
        return paginate(data, page, per_page) if isinstance(data, list) else {"note": "No packages", "raw": data}
    return paginate(demo_data.get_packages(), page, per_page)

@router.get("/billing")
def billing():
    if is_live():
        return cached("gh_billing", lambda: __import__("app.services.live_github", fromlist=["get_billing_summary"]).get_billing_summary(), ttl=120)
    return {"error": "demo mode"}
