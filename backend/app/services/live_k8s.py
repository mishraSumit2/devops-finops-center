import subprocess, json, os
KUBECONFIG = os.getenv("KUBECONFIG", "/app/kubeconfig")

def run_kubectl(args):
    cmd = ["kubectl", "--kubeconfig", KUBECONFIG] + args + ["-o", "json"]
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, timeout=10)
        return json.loads(out)
    except Exception as e:
        # try without -o json for get ns/pods fallback
        try:
            cmd2 = ["kubectl", "--kubeconfig", KUBECONFIG] + args
            out2 = subprocess.check_output(cmd2, stderr=subprocess.STDOUT, timeout=10)
            return {"raw": out2.decode()}
        except Exception as e2:
            return {"error": str(e), "detail": str(e2)}

def get_clusters_live():
    try:
        # For DigitalOcean, cluster name from kubeconfig
        import yaml
        cfg = yaml.safe_load(open(KUBECONFIG))
        clusters = []
        for c in cfg.get("clusters", []):
            clusters.append({"name": c["name"], "server": c["cluster"]["server"], "status": "healthy"})
        return clusters
    except Exception as e:
        return [{"name": "do-blr1-remcash-k8-cluster", "status": "unknown", "error": str(e)}]

def get_nodes_live():
    data = run_kubectl(["get", "nodes"])
    if "items" not in data:
        return {"error": data.get("error", "no data"), "raw": data}
    nodes=[]
    for i, item in enumerate(data["items"]):
        meta=item.get("metadata",{})
        status=item.get("status",{})
        alloc=status.get("allocatable",{})
        cpu=alloc.get("cpu","0")
        mem=alloc.get("memory","0Ki")
        nodes.append({
            "id": i+1,
            "name": meta.get("name"),
            "cpu": cpu,
            "memory": mem,
            "status": "Ready" if any(c.get("type")=="Ready" and c.get("status")=="True" for c in status.get("conditions",[])) else "NotReady",
            "cluster": "do-blr1-remcash-k8-cluster"
        })
    return nodes

def get_pods_live():
    data = run_kubectl(["get", "pods", "-A"])
    if "items" not in data:
        return {"error": data.get("error")}
    pods=[]
    for i, item in enumerate(data["items"][:100]):  # limit 100
        meta=item.get("metadata",{})
        spec=item.get("spec",{})
        status=item.get("status",{})
        pods.append({
            "id": i+1,
            "name": meta.get("name"),
            "namespace": meta.get("namespace"),
            "status": status.get("phase","Unknown"),
            "node": spec.get("nodeName",""),
            "restarts": sum(c.get("restartCount",0) for c in status.get("containerStatuses",[]) or []),
            "containers": len(spec.get("containers",[]))
        })
    return pods

def get_deployments_live():
    data = run_kubectl(["get", "deployments", "-A"])
    items=data.get("items",[])
    deps=[]
    for item in items[:50]:
        meta=item.get("metadata",{})
        spec=item.get("spec",{})
        status=item.get("status",{})
        deps.append({
            "name": meta.get("name"),
            "namespace": meta.get("namespace"),
            "replicas": spec.get("replicas",0),
            "available": status.get("availableReplicas",0),
            "status": "healthy" if spec.get("replicas")==status.get("availableReplicas") else "degraded"
        })
    return deps
