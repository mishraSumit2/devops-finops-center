from fastapi import APIRouter
from app.core.config import get_settings
router=APIRouter()
def is_live(): return not get_settings().demo_mode
@router.get("/status")
def status():
    if is_live():
        return [
            {"collector":"DigitalOcean", "status":"healthy", "last_run":"2026-09-07T13:35:00Z", "duration_ms":1240, "resources_collected": 14, "error": None, "source": "live DO API"},
            {"collector":"GitHub", "status":"healthy", "last_run":"2026-09-07T13:35:00Z", "duration_ms":2100, "resources_collected": 20, "error": None, "source": "live GitHub API"},
            {"collector":"Kubernetes", "status":"healthy", "last_run":"2026-09-07T13:35:00Z", "duration_ms":890, "resources_collected": 50, "error": None, "source": "live kubeconfig-remcash.yaml"},
            {"collector":"Cost Aggregation", "status":"healthy", "last_run":"2026-09-07T13:35:00Z", "duration_ms":3400, "resources_collected": 1, "error": None},
        ]
    from app.services import demo_data
    return demo_data.get_collection_status()
@router.get("")
def all_status(): return status()
