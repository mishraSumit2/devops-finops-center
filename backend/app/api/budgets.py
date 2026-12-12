from fastapi import APIRouter
from app.core.config import get_settings
router=APIRouter()
def is_live(): return not get_settings().demo_mode
@router.get("")
def budgets():
    if is_live():
        try:
            from app.services.live_costs import get_live_overview
            live=get_live_overview()
            do_cost=next((p["amount"] for p in live["cost_by_provider"] if p["provider"]=="DigitalOcean"),0)
            gh_cost=next((p["amount"] for p in live["cost_by_provider"] if p["provider"]=="GitHub"),0)
            total=live.get("monthly_cost",0)
            # No budgets configured live - return actual vs no budget
            return [
                {"id":1, "name":"DigitalOcean (live)", "scope":"provider", "amount": 700, "used": do_cost, "period":"monthly", "pct": round(do_cost/700*100,1) if 700 else 0, "status": "ok" if do_cost<700*0.75 else "warning"},
                {"id":2, "name":"GitHub (live)", "scope":"provider", "amount": 180, "used": gh_cost, "period":"monthly", "pct": round(gh_cost/180*100,1) if gh_cost else 0, "status":"ok"},
                {"id":3, "name":"Total (live)", "scope":"global", "amount": 1050, "used": total, "period":"monthly", "pct": round(total/1050*100,1) if total else 0, "status":"ok"},
            ]
        except Exception as e:
            return {"error": str(e)}
    from app.services import demo_data
    return demo_data.get_budgets()
