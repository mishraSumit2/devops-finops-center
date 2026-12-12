from datetime import datetime, timedelta
import random

# Seeded demo data - deterministic
random.seed(42)

def get_overview():
    return {
        "monthly_cost": 842.00,
        "projected_cost": 1021.00,
        "daily_burn_rate": 27.16,
        "potential_savings": 132.00,
        "infrastructure_resources": 47,
        "services": 28,
        "healthy_services": 22,
        "critical_issues": 3,
        "monthly_cost_change_pct": 8.4,
        "cost_by_provider": [
            {"provider": "DigitalOcean", "amount": 612, "cost_type": "actual"},
            {"provider": "GitHub", "amount": 143, "cost_type": "actual"},
            {"provider": "Other", "amount": 87, "cost_type": "estimated"},
        ],
        "cost_by_service": [
            {"service": "Kubernetes Nodes", "amount": 210, "cost_type": "actual"},
            {"service": "Block Storage", "amount": 142, "cost_type": "actual"},
            {"service": "GitHub Actions", "amount": 98, "cost_type": "actual"},
            {"service": "Load Balancers", "amount": 72, "cost_type": "actual"},
            {"service": "Droplets", "amount": 68, "cost_type": "actual"},
            {"service": "Container Registry", "amount": 54, "cost_type": "actual"},
            {"service": "Spaces", "amount": 48, "cost_type": "actual"},
            {"service": "GitHub Artifacts", "amount": 28, "cost_type": "actual"},
            {"service": "GitHub Packages", "amount": 17, "cost_type": "actual"},
            {"service": "Snapshots", "amount": 12, "cost_type": "estimated"},
        ],
        "cost_type_note": "Actual Provider Cost $842 vs Allocated Service Cost $801. Demo data labeled."
    }

def get_cost_trends(days=30):
    base = datetime.utcnow().date()
    points=[]
    for i in range(days):
        d = base - timedelta(days=days-1-i)
        # synthetic daily cost trending upward
        amount = 22 + (i % 7)*1.2 + random.uniform(-2,2) + (i/days)*5
        points.append({"date": d.isoformat(), "amount": round(amount,2)})
    prev = [{"date": p["date"], "amount": round(p["amount"]*0.92,2)} for p in points]
    return {"current": points, "previous": prev, "total_current": round(sum(p["amount"] for p in points),2), "total_previous": round(sum(p["amount"] for p in prev),2)}

def get_droplets():
    return [
        {"id":1, "name":"prod-app-01", "region":"nyc1", "size":"s-2vcpu-4gb", "cpu":2, "memory":4, "disk":80, "status":"active", "environment":"PROD", "monthly_cost":48, "avg_cpu":12, "avg_mem":34, "utilization":"Normal"},
        {"id":2, "name":"prod-app-02", "region":"nyc1", "size":"s-2vcpu-4gb", "cpu":2, "memory":4, "disk":80, "status":"active", "environment":"PROD", "monthly_cost":48, "avg_cpu":14, "avg_mem":31, "utilization":"Normal"},
        {"id":3, "name":"uat-worker-01", "region":"ams3", "size":"s-1vcpu-2gb", "cpu":1, "memory":2, "disk":50, "status":"active", "environment":"UAT", "monthly_cost":18, "avg_cpu":4, "avg_mem":11, "utilization":"Idle"},
        {"id":4, "name":"dev-bastion", "region":"sgp1", "size":"s-1vcpu-1gb", "cpu":1, "memory":1, "disk":25, "status":"active", "environment":"DEV", "monthly_cost":6, "avg_cpu":2, "avg_mem":18, "utilization":"Idle"},
        {"id":5, "name":"old-legacy-01", "region":"nyc1", "size":"s-4vcpu-8gb", "cpu":4, "memory":8, "disk":160, "status":"active", "environment":"UAT", "monthly_cost":48, "avg_cpu":3, "avg_mem":9, "utilization":"Idle"},
    ]

def get_volumes():
    return [
        {"id":1, "name":"vol-prod-db-01", "size_gb":100, "attached_to":"prod-app-01", "region":"nyc1", "environment":"PROD", "status":"attached", "monthly_cost":10, "last_used":"2026-09-06", "issue":None},
        {"id":2, "name":"old-volume-01", "size_gb":100, "attached_to":None, "region":"nyc1", "environment":"UAT", "status":"detached", "monthly_cost":10, "last_used":"2026-07-01", "issue":"Unused volume"},
        {"id":3, "name":"vol-uat-data", "size_gb":500, "attached_to":"uat-worker-01", "region":"ams3", "environment":"UAT", "status":"attached", "monthly_cost":50, "last_used":"2026-09-06", "issue":"Oversized volume"},
        {"id":4, "name":"vol-dev-tmp", "size_gb":50, "attached_to":None, "region":"sgp1", "environment":"DEV", "status":"detached", "monthly_cost":5, "last_used":"2026-06-15", "issue":"Detached volume"},
    ]

def get_load_balancers():
    return [
        {"id":1, "name":"lb-prod-main", "region":"nyc1", "status":"active", "backend_count":3, "traffic_gb":420, "environment":"PROD", "monthly_cost":12, "issue":None},
        {"id":2, "name":"lb-uat-internal", "region":"ams3", "status":"active", "backend_count":1, "traffic_gb":12, "environment":"UAT", "monthly_cost":12, "issue":None},
        {"id":3, "name":"lb-old-unused", "region":"nyc1", "status":"active", "backend_count":0, "traffic_gb":0, "environment":"DEV", "monthly_cost":12, "issue":"Unused LB - 0 backends"},
    ]

def get_spaces():
    return [
        {"id":1, "name":"prod-assets", "region":"nyc3", "storage_gb":240, "object_count":12400, "traffic_gb":180, "monthly_cost":18},
        {"id":2, "name":"uat-backups", "region":"ams3", "storage_gb":520, "object_count":3200, "traffic_gb":40, "monthly_cost":22},
        {"id":3, "name":"dev-logs", "region":"sgp1", "storage_gb":80, "object_count":89000, "traffic_gb":10, "monthly_cost":8},
    ]

def get_registries():
    return [
        {"id":1, "repository":"remcash/backend", "tag":"v1.4.2", "size_mb":340, "last_updated":"2026-09-05", "pull_count":1200, "storage_cost":4.2, "issue":None},
        {"id":2, "repository":"remcash/backend", "tag":"v1.3.9", "size_mb":335, "last_updated":"2026-06-10", "pull_count":12, "storage_cost":4.1, "issue":"Old image >90 days"},
        {"id":3, "repository":"geoserver/geoserver", "tag":"<none>", "size_mb":890, "last_updated":"2026-08-01", "pull_count":0, "storage_cost":8.9, "issue":"Untagged image"},
        {"id":4, "repository":"apisix/apisix", "tag":"3.8", "size_mb":210, "last_updated":"2026-09-01", "pull_count":540, "storage_cost":2.1, "issue":None},
    ]

def get_github_actions():
    return {
        "total_runs": 1240,
        "total_runtime_hours": 86,
        "minutes_used": 5160,
        "included_minutes": 3000,
        "additional_minutes": 2160,
        "estimated_cost": 98,
        "by_repo": [
            {"repo":"remcash/backend", "runs":420, "runtime_hours":28, "cost":34},
            {"repo":"remcash/frontend", "runs":310, "runtime_hours":22, "cost":26},
            {"repo":"geoserver/custom", "runs":180, "runtime_hours":12, "cost":14},
            {"repo":"infra/terraform", "runs":110, "runtime_hours":8, "cost":9},
        ]
    }

def get_workflows():
    return [
        {"id":1, "workflow":"build-and-push", "repository":"remcash/backend", "runs":184, "runtime_minutes":840, "avg_runtime":4.5, "failure_rate":4.2, "estimated_cost":24},
        {"id":2, "workflow":"ci-test", "repository":"remcash/backend", "runs":320, "runtime_minutes":960, "avg_runtime":3.0, "failure_rate":8.1, "estimated_cost":18},
        {"id":3, "workflow":"deploy-uat", "repository":"remcash/frontend", "runs":92, "runtime_minutes":552, "avg_runtime":6.0, "failure_rate":12.0, "estimated_cost":16},
        {"id":4, "workflow":"e2e-tests", "repository":"remcash/frontend", "runs":64, "runtime_minutes":768, "avg_runtime":12.0, "failure_rate":15.5, "estimated_cost":22},
        {"id":5, "workflow":"terraform-apply", "repository":"infra/terraform", "runs":38, "runtime_minutes":342, "avg_runtime":9.0, "failure_rate":2.6, "estimated_cost":9},
    ]

def get_artifacts():
    return [
        {"id":1, "name":"backend-build-184", "repository":"remcash/backend", "size_mb":340, "age_days":12, "retention_days":90, "storage_cost":1.2, "issue":None},
        {"id":2, "name":"frontend-dist-92", "repository":"remcash/frontend", "size_mb":210, "age_days":95, "retention_days":90, "storage_cost":0.9, "issue":"Exceeds retention"},
        {"id":3, "name":"e2e-videos-64", "repository":"remcash/frontend", "size_mb":2400, "age_days":45, "retention_days":30, "storage_cost":8.4, "issue":"Large + Old"},
        {"id":4, "name":"terraform-plan-38", "repository":"infra/terraform", "size_mb":45, "age_days":5, "retention_days":30, "storage_cost":0.1, "issue":None},
    ]

def get_packages():
    return [
        {"id":1, "package":"remcash/backend", "repository":"remcash/backend", "tag":"v1.4.2", "size_mb":340, "downloads":1200, "last_updated":"2026-09-05", "storage":4.2, "estimated_cost":4.2},
        {"id":2, "package":"remcash/backend", "repository":"remcash/backend", "tag":"v1.3.0", "size_mb":330, "downloads":3, "last_updated":"2026-05-20", "storage":3.3, "estimated_cost":3.3},
        {"id":3, "package":"geoserver/custom", "repository":"geoserver/custom", "tag":"latest", "size_mb":890, "downloads":45, "last_updated":"2026-08-28", "storage":8.9, "estimated_cost":8.9},
    ]

def get_services():
    return [
        {"id":1, "name":"APISIX", "environment":"PROD", "type":"Gateway", "version":"3.8", "status":"healthy", "cpu":12, "memory":28, "storage":0, "dependencies":"Keycloak, Backend", "infrastructure_cost":24, "last_deployment":"2026-09-05"},
        {"id":2, "name":"PostgreSQL/PostGIS", "environment":"PROD", "type":"Database", "version":"15", "status":"healthy", "cpu":34, "memory":62, "storage":240, "dependencies":"", "infrastructure_cost":42, "last_deployment":"2026-08-20"},
        {"id":3, "name":"Redis", "environment":"PROD", "type":"Cache", "version":"7.2", "status":"healthy", "cpu":18, "memory":44, "storage":10, "dependencies":"", "infrastructure_cost":12, "last_deployment":"2026-09-01"},
        {"id":4, "name":"Kafka", "environment":"PROD", "type":"Queue", "version":"3.6", "status":"warning", "cpu":56, "memory":71, "storage":120, "dependencies":"Zookeeper", "infrastructure_cost":36, "last_deployment":"2026-09-03"},
        {"id":5, "name":"Zookeeper", "environment":"PROD", "type":"Coordination", "version":"3.8", "status":"healthy", "cpu":9, "memory":22, "storage":20, "dependencies":"", "infrastructure_cost":12, "last_deployment":"2026-08-25"},
        {"id":6, "name":"Grafana", "environment":"PROD", "type":"Observability", "version":"10.4", "status":"healthy", "cpu":6, "memory":18, "storage":20, "dependencies":"Prometheus, Loki", "infrastructure_cost":8, "last_deployment":"2026-09-02"},
        {"id":7, "name":"Loki", "environment":"PROD", "type":"Logging", "version":"2.9", "status":"healthy", "cpu":22, "memory":38, "storage":180, "dependencies":"", "infrastructure_cost":14, "last_deployment":"2026-09-01"},
        {"id":8, "name":"Prometheus", "environment":"PROD", "type":"Monitoring", "version":"2.51", "status":"healthy", "cpu":18, "memory":42, "storage":120, "dependencies":"", "infrastructure_cost":16, "last_deployment":"2026-08-30"},
        {"id":9, "name":"GeoServer", "environment":"PROD", "type":"GIS", "version":"2.24", "status":"degraded", "cpu":78, "memory":84, "storage":80, "dependencies":"PostgreSQL", "infrastructure_cost":18, "last_deployment":"2026-09-04"},
        {"id":10, "name":"Keycloak", "environment":"PROD", "type":"Auth", "version":"24", "status":"healthy", "cpu":14, "memory":32, "storage":20, "dependencies":"PostgreSQL", "infrastructure_cost":14, "last_deployment":"2026-08-28"},
        {"id":11, "name":"remcash-backend", "environment":"PROD", "type":"Backend", "version":"1.4.2", "status":"healthy", "cpu":28, "memory":48, "storage":10, "dependencies":"PostgreSQL, Redis, Kafka", "infrastructure_cost":28, "last_deployment":"2026-09-06"},
        {"id":12, "name":"remcash-frontend", "environment":"PROD", "type":"Frontend", "version":"1.4.2", "status":"healthy", "cpu":4, "memory":12, "storage":0, "dependencies":"APISIX", "infrastructure_cost":6, "last_deployment":"2026-09-06"},
        {"id":13, "name":"remcash-backend", "environment":"UAT", "type":"Backend", "version":"1.4.1", "status":"warning", "cpu":42, "memory":55, "storage":10, "dependencies":"PostgreSQL, Redis", "infrastructure_cost":22, "last_deployment":"2026-09-04"},
        {"id":14, "name":"remcash-backend", "environment":"DEV", "type":"Backend", "version":"1.4.3-dev", "status":"down", "cpu":0, "memory":0, "storage":10, "dependencies":"PostgreSQL, Redis", "infrastructure_cost":8, "last_deployment":"2026-09-06"},
        {"id":15, "name":"notification-service", "environment":"PROD", "type":"Backend", "version":"0.9.1", "status":"healthy", "cpu":16, "memory":26, "storage":5, "dependencies":"Kafka, PostgreSQL", "infrastructure_cost":10, "last_deployment":"2026-09-03"},
    ]

def get_k8s_clusters():
    return [
        {"id":1, "name":"prod-nyc1-k8s", "status":"healthy", "nodes":3, "pods":42, "cpu_pct":42, "mem_pct":58, "version":"1.29"},
        {"id":2, "name":"uat-ams3-k8s", "status":"warning", "nodes":2, "pods":24, "cpu_pct":68, "mem_pct":74, "version":"1.29"},
        {"id":3, "name":"dev-sgp1-k8s", "status":"healthy", "nodes":1, "pods":12, "cpu_pct":22, "mem_pct":31, "version":"1.28"},
    ]

def get_k8s_nodes():
    return [
        {"id":1, "name":"prod-pool-abc1", "cluster":"prod-nyc1-k8s", "cpu":4, "memory_gb":8, "status":"Ready", "pods":14, "cpu_pct":38, "mem_pct":52, "cost":70},
        {"id":2, "name":"prod-pool-abc2", "cluster":"prod-nyc1-k8s", "cpu":4, "memory_gb":8, "status":"Ready", "pods":15, "cpu_pct":44, "mem_pct":61, "cost":70},
        {"id":3, "name":"prod-pool-abc3", "cluster":"prod-nyc1-k8s", "cpu":4, "memory_gb":8, "status":"Ready", "pods":13, "cpu_pct":41, "mem_pct":59, "cost":70},
        {"id":4, "name":"uat-pool-xyz1", "cluster":"uat-ams3-k8s", "cpu":2, "memory_gb":4, "status":"Ready", "pods":12, "cpu_pct":72, "mem_pct":78, "cost":48},
        {"id":5, "name":"uat-pool-xyz2", "cluster":"uat-ams3-k8s", "cpu":2, "memory_gb":4, "status":"Ready", "pods":12, "cpu_pct":64, "mem_pct":70, "cost":48},
    ]

def get_k8s_pods():
    return [
        {"id":1, "name":"apisix-7d9f8-abc", "namespace":"prod", "status":"Running", "restarts":0, "cpu_m":120, "mem_mb":256, "node":"prod-pool-abc1", "deployment":"apisix"},
        {"id":2, "name":"remcash-backend-6c4f-xyz", "namespace":"prod", "status":"Running", "restarts":1, "cpu_m":340, "mem_mb":512, "node":"prod-pool-abc2", "deployment":"remcash-backend"},
        {"id":3, "name":"geoserver-5b8c-def", "namespace":"prod", "status":"CrashLoopBackOff", "restarts":12, "cpu_m":12, "mem_mb":128, "node":"prod-pool-abc1", "deployment":"geoserver"},
        {"id":4, "name":"kafka-0", "namespace":"prod", "status":"Running", "restarts":0, "cpu_m":420, "mem_mb":1024, "node":"prod-pool-abc3", "deployment":"kafka"},
        {"id":5, "name":"notification-consumer-8a1b", "namespace":"prod", "status":"Pending", "restarts":0, "cpu_m":0, "mem_mb":0, "node":"", "deployment":"notification-service"},
        {"id":6, "name":"loki-0", "namespace":"prod", "status":"Running", "restarts":2, "cpu_m":180, "mem_mb":384, "node":"prod-pool-abc2", "deployment":"loki"},
    ]

def get_docker_servers():
    return [
        {"id":1, "hostname":"docker-prod-01", "status":"healthy", "containers":8, "images":12, "volumes":5, "cpu_pct":34, "mem_pct":42},
        {"id":2, "hostname":"docker-uat-01", "status":"healthy", "containers":6, "images":9, "volumes":4, "cpu_pct":28, "mem_pct":31},
    ]

def get_docker_containers():
    return [
        {"id":1, "name":"apisix", "image":"apache/apisix:3.8", "status":"running", "health":"healthy", "cpu":8, "memory":12, "restart_count":0, "uptime":"12 days", "environment":"PROD"},
        {"id":2, "name":"postgres-postgis", "image":"postgis/postgis:15-3.4", "status":"running", "health":"healthy", "cpu":14, "memory":36, "restart_count":1, "uptime":"12 days", "environment":"PROD"},
        {"id":3, "name":"redis", "image":"redis:7-alpine", "status":"running", "health":"healthy", "cpu":4, "memory":8, "restart_count":0, "uptime":"12 days", "environment":"PROD"},
        {"id":4, "name":"geoserver", "image":"kartoza/geoserver:2.24", "status":"running", "health":"unhealthy", "cpu":22, "memory":42, "restart_count":5, "uptime":"2 hours", "environment":"PROD"},
        {"id":5, "name":"remcash-worker", "image":"remcash/backend:1.4.2", "status":"exited", "health":"unhealthy", "cpu":0, "memory":0, "restart_count":8, "uptime":"0", "environment":"UAT"},
    ]

def get_optimization():
    return [
        {"id":1, "title":"Unused Block Storage", "resource":"old-volume-01", "type":"Idle Resources", "severity":"high", "monthly_saving":10, "annual_saving":120, "recommendation":"Delete after validation. Detached 67 days."},
        {"id":2, "title":"Idle Droplet", "resource":"old-legacy-01 (s-4vcpu-8gb)", "type":"Rightsizing", "severity":"high", "monthly_saving":48, "annual_saving":576, "recommendation":"Avg CPU 3%, Mem 9%. Resize to s-1vcpu-2gb or terminate."},
        {"id":3, "title":"Oversized Volume", "resource":"vol-uat-data 500GB", "type":"Rightsizing", "severity":"medium", "monthly_saving":30, "annual_saving":360, "recommendation":"Usage 22% (110GB). Downsize to 200GB."},
        {"id":4, "title":"Artifact Retention", "resource":"GitHub Artifacts 146GB", "type":"Storage Cleanup", "severity":"medium", "monthly_saving":18, "annual_saving":216, "recommendation":"Reduce retention from 90 to 30 days for e2e-videos."},
        {"id":5, "title":"Untagged Images", "resource":"Container Registry 3 images", "type":"Storage Cleanup", "severity":"low", "monthly_saving":8, "annual_saving":96, "recommendation":"Delete untagged and old images >60d."},
        {"id":6, "title":"Unused Load Balancer", "resource":"lb-old-unused", "type":"Idle Resources", "severity":"high", "monthly_saving":12, "annual_saving":144, "recommendation":"0 backends, 0 traffic 30d. Delete."},
        {"id":7, "title":"Idle Droplet dev-bastion", "resource":"dev-bastion", "type":"Idle Resources", "severity":"low", "monthly_saving":6, "annual_saving":72, "recommendation":"Consider stopping outside business hours."},
    ]

def get_budgets():
    return [
        {"id":1, "name":"DigitalOcean", "scope":"provider", "amount":700, "used":612, "period":"monthly", "pct":87.4, "status":"warning"},
        {"id":2, "name":"GitHub", "scope":"provider", "amount":180, "used":143, "period":"monthly", "pct":79.4, "status":"warning"},
        {"id":3, "name":"PROD", "scope":"environment", "amount":500, "used":421, "period":"monthly", "pct":84.2, "status":"warning"},
        {"id":4, "name":"UAT", "scope":"environment", "amount":300, "used":210, "period":"monthly", "pct":70, "status":"ok"},
        {"id":5, "name":"DEV", "scope":"environment", "amount":150, "used":86, "period":"monthly", "pct":57.3, "status":"ok"},
        {"id":6, "name":"Monthly Total", "scope":"global", "amount":1050, "used":842, "period":"monthly", "pct":80.2, "status":"warning"},
    ]

def get_alerts():
    return [
        {"id":1, "title":"Budget threshold 80% exceeded", "severity":"warning", "type":"budget", "message":"Monthly Total $842/1050 (80.2%)", "created_at":"2026-09-06T10:30:00Z", "resolved":False},
        {"id":2, "title":"Pod CrashLoopBackOff", "severity":"critical", "type":"kubernetes", "message":"geoserver-5b8c-def restarting (12 restarts)", "created_at":"2026-09-06T09:15:00Z", "resolved":False},
        {"id":3, "title":"Service degraded", "severity":"warning", "type":"service", "message":"GeoServer degraded - high CPU 78%", "created_at":"2026-09-06T08:45:00Z", "resolved":False},
        {"id":4, "title":"Cost spike detected", "severity":"warning", "type":"cost", "message":"GitHub Actions +23% vs last week", "created_at":"2026-09-05T16:20:00Z", "resolved":False},
        {"id":5, "title":"Unused resource", "severity":"info", "type":"optimization", "message":"old-volume-01 detached 67 days", "created_at":"2026-09-05T14:00:00Z", "resolved":False},
        {"id":6, "title":"Container unhealthy", "severity":"critical", "type":"docker", "message":"geoserver unhealthy on docker-prod-01", "created_at":"2026-09-06T11:00:00Z", "resolved":False},
    ]

def get_collection_status():
    return [
        {"collector":"DigitalOcean", "status":"healthy", "last_run":"2026-09-06T11:33:00Z", "duration_ms":1240, "resources_collected":47, "error":None},
        {"collector":"GitHub", "status":"healthy", "last_run":"2026-09-06T11:31:00Z", "duration_ms":2100, "resources_collected":32, "error":None},
        {"collector":"Kubernetes", "status":"healthy", "last_run":"2026-09-06T11:34:00Z", "duration_ms":890, "resources_collected":68, "error":None},
        {"collector":"Docker", "status":"healthy", "last_run":"2026-09-06T11:32:00Z", "duration_ms":560, "resources_collected":14, "error":None},
        {"collector":"Cost Aggregation", "status":"healthy", "last_run":"2026-09-06T06:00:00Z", "duration_ms":3400, "resources_collected":120, "error":None},
    ]

def get_environments():
    return [
        {"name":"PROD", "monthly_cost":421, "services":15, "healthy":12, "warning":2, "critical":1, "resources":28},
        {"name":"UAT", "monthly_cost":210, "services":8, "healthy":6, "warning":1, "critical":1, "resources":12},
        {"name":"DEV", "monthly_cost":86, "services":5, "healthy":4, "warning":0, "critical":1, "resources":7},
    ]
