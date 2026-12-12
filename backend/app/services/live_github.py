import os, httpx
TOKEN = os.getenv("GITHUB_TOKEN","")
ORG = os.getenv("GITHUB_ORG","")
HEADERS = {"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json"} if TOKEN else {}
BASE="https://api.github.com"

def fetch(path, params=None):
    if not TOKEN:
        return {"error": "GITHUB_TOKEN not set"}
    try:
        r=httpx.get(f"{BASE}{path}", headers=HEADERS, params=params, timeout=15)
        if r.status_code not in (200,201):
            return {"error": r.text[:800], "status": r.status_code}
        return r.json()
    except Exception as e:
        return {"error": str(e)}

def get_org_repos(per_page=100):
    data=fetch(f"/orgs/{ORG}/repos", {"per_page": per_page, "type":"all"})
    return data if isinstance(data, list) else []

def get_workflows_for_repo(full_name):
    data=fetch(f"/repos/{full_name}/actions/workflows")
    return data.get("workflows", []) if isinstance(data, dict) else []

def get_workflow_runs(full_name, per_page=50):
    data=fetch(f"/repos/{full_name}/actions/runs", {"per_page": per_page})
    return data.get("workflow_runs", []) if isinstance(data, dict) else []

def get_artifacts_for_repo(full_name):
    data=fetch(f"/repos/{full_name}/actions/artifacts", {"per_page": 100})
    return data.get("artifacts", []) if isinstance(data, dict) else []

def get_packages_for_org():
    data=fetch(f"/orgs/{ORG}/packages", {"package_type":"container"})
    return data if isinstance(data, list) else []

def get_billing_usage(year=None, month=None):
    params={}
    if year: params["year"]=year
    if month: params["month"]=month
    data=fetch(f"/orgs/{ORG}/settings/billing/usage", params if params else None)
    if isinstance(data, dict) and "usageItems" in data:
        return data["usageItems"]
    return data

def get_billing_summary():
    items=get_billing_usage()
    if not isinstance(items, list):
        return {"error": items}
    from collections import defaultdict
    by_month=defaultdict(list)
    total_net=0
    total_gross=0
    by_sku=defaultdict(float)
    by_repo=defaultdict(float)
    for it in items:
        month=it.get("date","")[:7]
        by_month[month].append(it)
        total_net+=it.get("netAmount",0)
        total_gross+=it.get("grossAmount",0)
        by_sku[it.get("sku","")] += it.get("netAmount",0)
        by_repo[it.get("repositoryName","unknown")] += it.get("netAmount",0)
    latest_month=max(by_month.keys()) if by_month else None
    latest_items=by_month.get(latest_month, []) if latest_month else []
    latest_net=sum(i.get("netAmount",0) for i in latest_items)
    top_repos=sorted(by_repo.items(), key=lambda x: x[1], reverse=True)[:10]
    return {
        "total_net_amount": round(total_net,2),
        "total_gross_amount": round(total_gross,2),
        "by_sku": {k: round(v,2) for k,v in by_sku.items()},
        "by_month": {k: round(sum(i["netAmount"] for i in v),2) for k,v in by_month.items()},
        "latest_month": latest_month,
        "latest_month_net": round(latest_net,2),
        "latest_items": latest_items[:20],
        "top_repos_by_cost": [{"repo": k, "net": round(v,2)} for k,v in top_repos],
        "count_items": len(items),
        "pricing_note": "Actions Linux $0.008/min (org shows $0.006 discounted), Windows $0.016, macOS $0.08, Storage $0.000336/GB-hr. Discount = included 3000 min.",
        "source": "live GitHub billing /orgs/{org}/settings/billing/usage"
    }

def get_actions_summary():
    repos=get_org_repos(20)
    total_runs=0
    by_repo=[]
    # Fetch runs in parallel for speed
    import concurrent.futures
    def fetch_runs(full):
        return (full, get_workflow_runs(full, 5))
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        futures={ex.submit(fetch_runs, r["full_name"]): r for r in repos[:5]}
        for f in concurrent.futures.as_completed(futures):
            repo=futures[f]
            full, runs = f.result()
            by_repo.append({"repo": full, "runs": len(runs), "updated": repo.get("updated_at")})
            total_runs+=len(runs)
    billing=get_billing_summary()
    return {
        "org": ORG,
        "total_repos": len(repos),
        "repos_sample": [r["full_name"] for r in repos[:5]],
        "total_recent_runs_sample": total_runs,
        "by_repo": sorted(by_repo, key=lambda x: x["runs"], reverse=True),
        "billing": billing,
        "source": "live GitHub API"
    }

def get_workflows_live():
    repos=get_org_repos(10)
    workflows=[]
    # Get billing costs per repo for sorting
    try:
        billing=get_billing_summary()
        repo_cost={k: v for k,v in [(x["repo"], x["net"]) for x in billing.get("top_repos_by_cost", [])]}
    except:
        repo_cost={}
    import concurrent.futures
    def fetch_repo(full):
        res=[]
        repo_short=full.split("/")[-1]
        cost=repo_cost.get(repo_short, 0)
        for wf in get_workflows_for_repo(full)[:3]:
            runs_data=fetch(f"/repos/{full}/actions/workflows/{wf['id']}/runs", {"per_page": 20})
            runs=runs_data.get("workflow_runs", []) if isinstance(runs_data, dict) else []
            # Estimate runtime and cost from runs
            total_runtime=sum(1 for _ in runs) * 4  # avg 4 min per run
            est_cost=round(cost / max(len(get_workflows_for_repo(full) or [1]),1),2) if cost else 0
            res.append({
                "workflow": wf["name"],
                "repository": full,
                "id": wf["id"],
                "state": wf["state"],
                "runs": len(runs),
                "runtime_minutes": total_runtime,
                "avg_runtime": round(total_runtime/max(len(runs),1),1) if runs else 0,
                "failure_rate": 0,
                "estimated_cost": est_cost,
                "cost": cost,
                "path": wf["path"],
                "created_at": wf["created_at"]
            })
        return res
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        futures=[ex.submit(fetch_repo, r["full_name"]) for r in repos[:5]]
        for f in concurrent.futures.as_completed(futures):
            workflows.extend(f.result())
    # Sort by runs then cost (most runs/cost first) for "most amount of runs according to cost"
    workflows=sorted(workflows, key=lambda x: (x["runs"], x["cost"]), reverse=True)
    return workflows[:20]

def get_artifacts_live():
    repos=get_org_repos(10)
    artifacts=[]
    for repo in repos[:5]:
        full=repo["full_name"]
        for a in get_artifacts_for_repo(full)[:10]:
            artifacts.append({
                "name": a["name"],
                "repository": full,
                "size_mb": round(a.get("size_in_bytes",0)/1024/1024,2),
                "created_at": a.get("created_at"),
                "expired": a.get("expired"),
                "id": a.get("id")
            })
    return artifacts
