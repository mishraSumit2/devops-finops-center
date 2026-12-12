from .base import ProviderAdapter
import os, httpx
class DigitalOceanAdapter(ProviderAdapter):
    def __init__(self, token=None):
        self.token = token or os.getenv("DIGITALOCEAN_TOKEN","")
        self.base = "https://api.digitalocean.com/v2"
    async def get_resources(self):
        if not self.token:
            return {"status": "demo", "message": "DIGITALOCEAN_TOKEN not set - returning demo data"}
        async with httpx.AsyncClient() as c:
            r= await c.get(f"{self.base}/droplets", headers={"Authorization": f"Bearer {self.token}"})
            return r.json()
    def get_costs(self): return {"note": "DO does not expose precise billing via API - estimated/allocated"}
    def get_usage(self): return {"note": "Unavailable via public API"}
    def get_health(self): return {"status": "unknown"}
    def get_metadata(self): return {"provider": "DigitalOcean", "adapter": "DigitalOceanAdapter"}
