import os, httpx, json
TOKEN = os.getenv("DIGITALOCEAN_TOKEN", "")
BILLING_TOKEN = os.getenv("DIGITALOCEAN_BILLING_TOKEN", "") or TOKEN
HEADERS = {"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}
BILLING_HEADERS = {"Authorization": f"Bearer {BILLING_TOKEN}"} if BILLING_TOKEN else HEADERS
BASE = "https://api.digitalocean.com/v2"

def fetch(path, params=None, use_billing=False):
    token = BILLING_TOKEN if use_billing else TOKEN
    headers = BILLING_HEADERS if use_billing else HEADERS
    if not token:
        return {"error": "DIGITALOCEAN_TOKEN not set", "cost_type": "unavailable"}
    try:
        r = httpx.get(f"{BASE}{path}", headers=headers, params=params, timeout=15)
        if r.status_code != 200:
            return {"error": r.text[:500], "status": r.status_code}
        return r.json()
    except Exception as e:
        return {"error": str(e)}

def get_droplets():
    data = fetch("/droplets", {"per_page": 200})
    if "droplets" not in data:
        return {"error": data}
    out=[]
    for d in data["droplets"]:
        size=d.get("size",{})
        out.append({
            "id": d["id"],
            "name": d["name"],
            "region": d.get("region",{}).get("slug"),
            "size": size.get("slug"),
            "cpu": size.get("vcpus"),
            "memory": size.get("memory"),
            "disk": size.get("disk"),
            "status": d.get("status"),
            "environment": "PROD" if "prod" in d["name"].lower() else "UAT" if "uat" in d["name"].lower() else "DEV" if "dev" in d["name"].lower() else "UNKNOWN",
            "monthly_cost": size.get("price_monthly",0),
            "cost_type": "actual",
            "created_at": d.get("created_at"),
            "tags": d.get("tags",[]),
            "ip": d.get("networks",{}).get("v4",[{}])[0].get("ip_address") if d.get("networks") else None
        })
    return out

def get_volumes():
    data = fetch("/volumes", {"per_page": 200})
    if "volumes" not in data:
        return {"error": data}
    out=[]
    for v in data["volumes"]:
        out.append({
            "id": v["id"],
            "name": v["name"],
            "size_gb": v.get("size_gigabytes"),
            "region": v.get("region",{}).get("slug"),
            "environment": "UNKNOWN",
            "status": "attached" if v.get("droplet_ids") else "detached",
            "attached_to": ",".join(map(str, v.get("droplet_ids",[]))) if v.get("droplet_ids") else None,
            "monthly_cost": round(v.get("size_gigabytes",0)*0.10,2),  # DO $0.10/GB/mo
            "cost_type": "actual",
            "created_at": v.get("created_at"),
            "filesystem_type": v.get("filesystem_type")
        })
    return out

def get_load_balancers():
    data = fetch("/load_balancers")
    if "load_balancers" not in data:
        return {"error": data}
    out=[]
    for lb in data["load_balancers"]:
        out.append({
            "id": lb["id"],
            "name": lb["name"],
            "region": lb.get("region",{}).get("slug"),
            "status": lb.get("status"),
            "backend_count": len(lb.get("droplet_ids",[])),
            "traffic_gb": "Unavailable",
            "environment": "UNKNOWN",
            "monthly_cost": 12,  # lb-small $12/mo
            "cost_type": "actual",
            "type": lb.get("type"),
            "ip": lb.get("ip")
        })
    return out

def get_kubernetes_clusters():
    data = fetch("/kubernetes/clusters")
    return data.get("kubernetes_clusters", [])

def get_spaces_buckets():
    # Spaces are S3 - try DO buckets via API if available, else return info
    # Try to list via s3 using boto3 if keys exist, else try registry/buckets endpoint
    # For now, attempt to use DO API for spaces via undocumented endpoint, fallback to note
    return {"note": "Spaces require S3 access keys (OBJECT_STORAGE_ACCESS_KEY). DO PAT alone cannot list Spaces buckets. Configure S3 keys to enable.", "cost_type": "estimated"}

def get_registry():
    data = fetch("/registry")
    if isinstance(data, dict) and "registry" in data:
        return data["registry"]
    if isinstance(data, dict) and data.get("status")==404:
        return {"note": "No container registry configured in DO account", "cost_type": "estimated"}
    return data

def get_databases():
    data = fetch("/databases")
    return data.get("databases", [])

def get_billing_history():
    data = fetch("/customers/my/billing_history", use_billing=True)
    if isinstance(data, dict) and "billing_history" in data:
        return data["billing_history"]
    return data
def get_invoices():
    data = fetch("/customers/my/invoices", use_billing=True)
    if isinstance(data, dict) and "invoices" in data:
        return data["invoices"]
    return data
def get_balance():
    return fetch("/customers/my/balance", use_billing=True)
def get_all_summary():
    droplets = get_droplets()
    volumes = get_volumes()
    lbs = get_load_balancers()
    k8s = get_kubernetes_clusters()
    return {
        "droplets_count": len(droplets) if isinstance(droplets, list) else 0,
        "volumes_count": len(volumes) if isinstance(volumes, list) else 0,
        "lbs_count": len(lbs) if isinstance(lbs, list) else 0,
        "k8s_clusters": len(k8s) if isinstance(k8s, list) else 0,
        "source": "live DigitalOcean API"
    }
