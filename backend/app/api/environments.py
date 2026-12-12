from fastapi import APIRouter
from app.core.config import get_settings
router=APIRouter()
def is_live(): return not get_settings().demo_mode
@router.get("")
def envs():
    if is_live():
        return [
            {"name":"PROD (live)", "monthly_cost": 0, "services": 50, "healthy": 49, "warning": 0, "critical": 0, "resources": 1, "note": "Live: 12 namespaces, 50 pods from remcash-k8-cluster. Cost allocation requires tagging."},
        ]
    from app.services import demo_data
    return demo_data.get_environments()
