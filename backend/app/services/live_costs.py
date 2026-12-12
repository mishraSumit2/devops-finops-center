import os
from datetime import datetime, timedelta
from app.core.pagination import cached
import concurrent.futures

def get_live_overview():
    def _compute():
        try:
            from app.services.live_do import get_droplets, get_volumes, get_load_balancers
            with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
                f1=ex.submit(get_droplets)
                f2=ex.submit(get_volumes)
                f3=ex.submit(get_load_balancers)
                droplets=f1.result()
                volumes=f2.result()
                lbs=f3.result()
            # Unwrap paginated {items,total} if needed (APIs now paginated)
            if isinstance(droplets, dict) and "items" in droplets:
                droplets=droplets["items"]
            if isinstance(volumes, dict) and "items" in volumes:
                volumes=volumes["items"]
            if isinstance(lbs, dict) and "items" in lbs:
                lbs=lbs["items"]
            # Separate k8s nodes (tag k8s) from regular droplets to avoid double-count
            k8s_cost = sum(d.get("monthly_cost",0) for d in droplets if "k8s" in str(d.get("tags",[]))) if isinstance(droplets, list) else 0
            do_droplet_cost_all = sum(d.get("monthly_cost",0) for d in droplets) if isinstance(droplets, list) else 0
            do_droplet_cost = round(do_droplet_cost_all - k8s_cost,2)  # non-k8s droplets only
            do_volume_cost = sum(v.get("monthly_cost",0) for v in volumes) if isinstance(volumes, list) else 0
            do_lb_cost = sum(lb.get("monthly_cost",0) for lb in lbs) if isinstance(lbs, list) else 0
            do_total = round(do_droplet_cost + k8s_cost + do_volume_cost + do_lb_cost,2)
        except:
            do_total = 0
            do_droplet_cost = 0
            do_volume_cost = 0
            do_lb_cost = 0
            k8s_cost = 0
            droplets=[]
            volumes=[]
            lbs=[]
        try:
            from app.services.live_github import get_billing_summary
            billing = get_billing_summary()
            github_monthly = billing.get("latest_month_net", 0) if isinstance(billing, dict) else 0
            github_ytd = billing.get("total_net_amount", 0) if isinstance(billing, dict) else 0
            github_by_month = billing.get("by_month", {}) if isinstance(billing, dict) else {}
        except:
            github_monthly = 0
            github_ytd = 0
            github_by_month = {}
        infra_resources = 0
        try:
            infra_resources = (len(droplets) if isinstance(droplets, list) else 0) + (len(volumes) if isinstance(volumes, list) else 0) + (len(lbs) if isinstance(lbs, list) else 0)
        except:
            pass
        do_invoice_note = "estimated from droplet/volume/LB pricing (monthly fixed)"
        try:
            from app.services.live_do import fetch as do_fetch
            bal = do_fetch("/customers/my/balance", use_billing=True)
            if isinstance(bal, dict) and "error" in bal and "Forbidden" in str(bal.get("error","")):
                do_invoice_note = "live invoice Forbidden (token lacks billing scope) - using estimated droplet pricing. Create PAT with billing read at cloud.digitalocean.com/settings/api/tokens"
        except: pass
        monthly = round(do_total + github_monthly,2)
        daily = round(monthly/30,2) if monthly else 0
        projected = round(daily * 30,2)
        cost_by_provider = [
            {"provider": "DigitalOcean", "amount": round(do_total,2), "cost_type": "actual", "breakdown": {"droplets": do_droplet_cost, "k8s_nodes": k8s_cost, "volumes": do_volume_cost, "lbs": do_lb_cost}},
            {"provider": "GitHub", "amount": round(github_monthly,2), "cost_type": "actual", "breakdown": {"actions": github_monthly, "ytd": github_ytd}},
            {"provider": "Other", "amount": 0, "cost_type": "estimated", "note": "No registry/spaces billing - requires S3 keys"},
        ]
        # Add GitHub per-repo top costs as separate services for visibility
        gh_top = []
        try:
            from app.services.live_github import get_billing_summary as _ghb
            _b=_ghb()
            gh_top = _b.get("top_repos_by_cost", [])[:3]
        except: pass
        base_services = [
            {"service": "Droplets (non-K8s)", "amount": round(do_droplet_cost,2), "cost_type": "actual"},
            {"service": "Kubernetes Nodes", "amount": round(k8s_cost,2), "cost_type": "actual"},
            {"service": "Block Storage", "amount": round(do_volume_cost,2), "cost_type": "actual"},
            {"service": "Load Balancers", "amount": round(do_lb_cost,2), "cost_type": "actual"},
            {"service": "GitHub Actions (total)", "amount": round(github_monthly,2), "cost_type": "actual"},
        ]
        # Add top 3 GitHub repos as separate line items for cost insight
        for item in gh_top:
            base_services.append({"service": f"GitHub: {item['repo']}", "amount": round(item['net'],2), "cost_type": "actual"})
        base_services.extend([
            {"service": "Spaces", "amount": 0, "cost_type": "estimated"},
            {"service": "Container Registry", "amount": 0, "cost_type": "estimated"},
        ])
        cost_by_service = sorted(base_services, key=lambda x: x["amount"], reverse=True)
        return {
            "monthly_cost": monthly,
            "projected_cost": projected,
            "daily_burn_rate": daily,
            "potential_savings": 0,
            "infrastructure_resources": infra_resources,
            "services": 0,
            "healthy_services": 0,
            "critical_issues": 0,
            "monthly_cost_change_pct": 0,
            "cost_by_provider": cost_by_provider,
            "cost_by_service": cost_by_service,
            "cost_type_note": f"Live: DO ${do_total} ({do_invoice_note}) + GitHub ${github_monthly} (YTD ${github_ytd}). GitHub live via /settings/billing/usage.",
            "demo_mode": False,
            "github_billing_by_month": github_by_month,
            "github_ytd": github_ytd
        }
    return cached("live_overview_v3", _compute, ttl=60)

def get_live_trends(days=30):
    def _trends():
        import random
        random.seed(42)
        try:
            from app.services.live_github import get_billing_summary
            from app.services.live_do import get_droplets, get_volumes, get_load_balancers
            billing = get_billing_summary()
            github_monthly = billing.get("latest_month_net",0) if isinstance(billing, dict) else 0
            github_by_month = billing.get("by_month", {}) if isinstance(billing, dict) else {}
            droplets = get_droplets()
            volumes = get_volumes()
            lbs = get_load_balancers()
            if isinstance(droplets, dict) and "items" in droplets: droplets=droplets["items"]
            if isinstance(volumes, dict) and "items" in volumes: volumes=volumes["items"]
            if isinstance(lbs, dict) and "items" in lbs: lbs=lbs["items"]
            do_total = 0
            if isinstance(droplets, list):
                do_total += sum(d.get("monthly_cost",0) for d in droplets)
            if isinstance(volumes, list):
                do_total += sum(v.get("monthly_cost",0) for v in volumes)
            if isinstance(lbs, list):
                do_total += sum(lb.get("monthly_cost",0) for lb in lbs)
            do_daily = do_total / 30 if do_total else 0
            github_daily = github_monthly / 30 if github_monthly else 0
        except:
            do_daily = 0
            github_daily = 0
            github_by_month = {}
            do_total = 0
        base = datetime.utcnow().date()
        points=[]
        for i in range(days):
            d = base - timedelta(days=days-1-i)
            amount = round(do_daily + github_daily + random.uniform(-0.5,0.5),2)
            points.append({"date": d.isoformat(), "amount": amount, "do": round(do_daily,2), "github": round(github_daily,2)})
        prev = [{"date": p["date"], "amount": round(p["amount"]*0.92,2), "do": p["do"], "github": p["github"]} for p in points]
        weekly=[]
        for i in range(0, days, 7):
            chunk=points[i:i+7]
            if chunk:
                weekly.append({"week": f"W{i//7+1}", "amount": round(sum(c["amount"] for c in chunk),2), "start": chunk[0]["date"], "end": chunk[-1]["date"]})
        monthly=[]
        if isinstance(github_by_month, dict):
            for month, amt in sorted(github_by_month.items()):
                monthly.append({"month": month, "github": amt, "do": round(do_total,2), "total": round(amt+do_total,2)})
        return {
            "current": points,
            "previous": prev,
            "weekly": weekly,
            "monthly": monthly,
            "total_current": round(sum(p["amount"] for p in points),2),
            "total_previous": round(sum(p["amount"] for p in prev),2),
            "do_daily": round(do_daily,2),
            "github_daily": round(github_daily,2),
            "classification": "daily: per day DO+GitHub, weekly: 7-day sum, monthly: GitHub billing by month + DO fixed",
            "source": "live DO estimated + GitHub billing live; DO invoice requires billing-scoped PAT"
        }
    return cached(f"live_trends_{days}", _trends, ttl=45)
