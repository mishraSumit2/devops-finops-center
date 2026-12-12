from .base import ProviderAdapter
class KubernetesAdapter(ProviderAdapter):
    def get_resources(self): return {"note":"Requires KUBECONFIG"}
    def get_costs(self): return {"cost_type":"allocated","note":"K8s has no native cost - allocated via node cost"}
    def get_usage(self): return {}
    def get_health(self): return {}
    def get_metadata(self): return {"provider":"Kubernetes"}
