from fastapi import APIRouter
from app.services import demo_data
from app.core.config import get_settings
router = APIRouter()
@router.get("/overview")
def overview():
    settings=get_settings()
    if not settings.demo_mode:
        try:
            from app.services.live_costs import get_live_overview
            live=get_live_overview()
            # Merge live k8s stats
            try:
                from app.services.live_k8s import get_clusters_live, get_pods_live
                clusters=get_clusters_live()
                pods=get_pods_live()
                live["infrastructure_resources"] = len(clusters) if isinstance(clusters, list) else live["infrastructure_resources"]
                live["services"] = len(pods) if isinstance(pods, list) else 0
                # Count running pods as healthy
                if isinstance(pods, list):
                    live["healthy_services"] = sum(1 for p in pods if p.get("status")=="Running")
                    live["critical_issues"] = sum(1 for p in pods if p.get("status") not in ["Running","Succeeded","Completed"])
            except: pass
            return live
        except Exception as e:
            return {"error": str(e), "fallback": demo_data.get_overview()}
    data=demo_data.get_overview()
    data["demo_mode"]=True
    return data
