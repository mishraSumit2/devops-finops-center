from .base import ProviderAdapter
class DockerAdapter(ProviderAdapter):
    def get_resources(self): return {}
    def get_costs(self): return {"cost_type":"allocated"}
    def get_usage(self): return {}
    def get_health(self): return {}
    def get_metadata(self): return {"provider":"Docker"}
