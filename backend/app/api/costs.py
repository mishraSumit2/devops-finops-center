from fastapi import APIRouter, Query
from app.services import demo_data
from app.core.config import get_settings
router = APIRouter()
settings_get=get_settings

def is_live():
    return not settings_get().demo_mode

@router.get("")
def costs():
    if is_live():
        try:
            from app.services.live_costs import get_live_overview
            return get_live_overview()
        except Exception as e:
            return {"error": str(e)}
    return demo_data.get_overview()

@router.get("/providers")
def providers():
    if is_live():
        try:
            from app.services.live_costs import get_live_overview
            return get_live_overview()["cost_by_provider"]
        except Exception as e:
            return {"error": str(e)}
    return demo_data.get_overview()["cost_by_provider"]

@router.get("/services")
def services():
    if is_live():
        try:
            from app.services.live_costs import get_live_overview
            return get_live_overview()["cost_by_service"]
        except Exception as e:
            return {"error": str(e)}
    return demo_data.get_overview()["cost_by_service"]

@router.get("/trends")
def trends(days: int = Query(30, ge=7, le=365)):
    if is_live():
        try:
            from app.services.live_costs import get_live_trends
            return get_live_trends(days)
        except Exception as e:
            return {"error": str(e)}
    return demo_data.get_cost_trends(days)

@router.get("/allocation")
def allocation():
    from app.services import demo_data as dd
    return {"by_environment": dd.get_environments(), "note":"allocated costs"}

@router.get("/budgets")
def budgets():
    return demo_data.get_budgets()
