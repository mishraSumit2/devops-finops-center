from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    database_url: str = "postgresql://finops:finops@localhost:5432/finops"
    redis_url: str = "redis://localhost:6379/0"
    digitalocean_token: str = ""
    digitalocean_billing_token: str = ""
    github_token: str = ""
    github_org: str = ""
    kubeconfig: str = ""  # path inside container, e.g. /app/kubeconfig or /root/.kube/config
    demo_mode: bool = True
    secret_key: str = "dev-secret"
    cors_origins: str = "http://localhost:3000,http://localhost:5173"
    class Config:
        env_file = ".env"
        extra = "ignore"

@lru_cache
def get_settings():
    return Settings()
