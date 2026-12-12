from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import PlainTextResponse
import time, logging

from app.api import overview, costs, infrastructure, github_api, services_api, kubernetes_api, docker_api, optimization, budgets, alerts, collection, environments, search
from app.core.database import Base, engine

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI(title="DevOps FinOps Center", version="1.0.0", description="Single pane of glass for DevOps FinOps")

# create tables on startup (demo)
try:
    Base.metadata.create_all(bind=engine)
    logger.info("DB tables created")
except Exception as e:
    logger.warning(f"DB not available at startup: {e} - running in demo in-memory mode")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

REQUEST_COUNT = Counter("http_requests_total", "Total requests", ["method","endpoint"])

@app.middleware("http")
async def add_metrics(request, call_next):
    start=time.time()
    response= await call_next(request)
    REQUEST_COUNT.labels(method=request.method, endpoint=request.url.path).inc()
    response.headers["X-Process-Time"]=str(time.time()-start)
    return response

@app.get("/health")
def health():
    from app.core.config import get_settings
    try:
        demo=get_settings().demo_mode
    except: demo=True
    return {"status":"healthy","demo_mode":demo,"live_kubeconfig_exists": __import__("os").path.exists(__import__("os").getenv("KUBECONFIG","/app/kubeconfig"))}

@app.get("/ready")
def ready():
    return {"status":"ready"}

@app.get("/metrics")
def metrics():
    return PlainTextResponse(generate_latest(), media_type=CONTENT_TYPE_LATEST)

# API routes
app.include_router(overview.router, prefix="/api", tags=["overview"])
app.include_router(costs.router, prefix="/api/costs", tags=["costs"])
app.include_router(infrastructure.router, prefix="/api/infrastructure", tags=["infrastructure"])
app.include_router(github_api.router, prefix="/api/github", tags=["github"])
app.include_router(services_api.router, prefix="/api/services", tags=["services"])
app.include_router(kubernetes_api.router, prefix="/api/kubernetes", tags=["kubernetes"])
app.include_router(docker_api.router, prefix="/api/docker", tags=["docker"])
app.include_router(optimization.router, prefix="/api/optimization", tags=["optimization"])
app.include_router(budgets.router, prefix="/api/budgets", tags=["budgets"])
app.include_router(alerts.router, prefix="/api/alerts", tags=["alerts"])
app.include_router(collection.router, prefix="/api/collection", tags=["collection"])
app.include_router(environments.router, prefix="/api/environments", tags=["environments"])
app.include_router(search.router, prefix="/api/search", tags=["search"])

@app.get("/api/health")
def api_health():
    return {"status":"ok"}

@app.get("/")
def root():
    return {"name":"DevOps FinOps Center","docs":"/docs","health":"/health"}

# Also expose /api/overview etc already via routers
