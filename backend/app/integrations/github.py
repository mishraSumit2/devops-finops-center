from .base import ProviderAdapter
import os, httpx
class GitHubAdapter(ProviderAdapter):
    def __init__(self, token=None, org=None):
        self.token = token or os.getenv("GITHUB_TOKEN","")
        self.org = org or os.getenv("GITHUB_ORG","")
    async def get_resources(self):
        if not self.token:
            return {"status":"demo", "message":"GITHUB_TOKEN not set"}
        async with httpx.AsyncClient() as c:
            r= await c.get(f"https://api.github.com/orgs/{self.org}/actions/billing/usage", headers={"Authorization": f"Bearer {self.token}"})
            return r.json() if r.status_code==200 else {"error": r.text}
    def get_costs(self): return {"note":"GitHub billing API available with token"}
    def get_usage(self): return {}
    def get_health(self): return {}
    def get_metadata(self): return {"provider":"GitHub"}
