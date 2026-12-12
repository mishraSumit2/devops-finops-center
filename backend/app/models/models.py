from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text, ForeignKey, Index
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Provider(Base):
    __tablename__="providers"
    id=Column(Integer, primary_key=True)
    name=Column(String, unique=True)
    type=Column(String)
    status=Column(String, default="active")

class Environment(Base):
    __tablename__="environments"
    id=Column(Integer, primary_key=True)
    name=Column(String, unique=True)
    color=Column(String)

class Resource(Base):
    __tablename__="resources"
    id=Column(Integer, primary_key=True)
    provider=Column(String, index=True)
    type=Column(String, index=True)
    name=Column(String)
    region=Column(String)
    environment=Column(String, index=True)
    status=Column(String)
    cpu=Column(Integer, nullable=True)
    memory_gb=Column(Float, nullable=True)
    disk_gb=Column(Integer, nullable=True)
    monthly_cost=Column(Float)
    cost_type=Column(String, default="actual") # actual, estimated, allocated
    utilization_cpu=Column(Float, nullable=True)
    utilization_mem=Column(Float, nullable=True)
    created_at=Column(DateTime, default=datetime.utcnow)

class Service(Base):
    __tablename__="services"
    id=Column(Integer, primary_key=True)
    name=Column(String)
    environment=Column(String, index=True)
    type=Column(String)
    version=Column(String)
    status=Column(String) # healthy, warning, degraded, critical, down
    cpu=Column(Float)
    memory=Column(Float)
    infrastructure_cost=Column(Float)
    last_deployment=Column(DateTime, default=datetime.utcnow)
    dependencies=Column(Text, default="")

class CostRecord(Base):
    __tablename__="cost_records"
    id=Column(Integer, primary_key=True)
    date=Column(DateTime, index=True)
    provider=Column(String, index=True)
    service=Column(String, index=True)
    environment=Column(String, index=True)
    amount=Column(Float)
    cost_type=Column(String) # actual, estimated, allocated
    category=Column(String)

class Budget(Base):
    __tablename__="budgets"
    id=Column(Integer, primary_key=True)
    name=Column(String)
    scope=Column(String)
    amount=Column(Float)
    used=Column(Float)
    period=Column(String, default="monthly")

class Alert(Base):
    __tablename__="alerts"
    id=Column(Integer, primary_key=True)
    title=Column(String)
    severity=Column(String) # info, warning, critical
    type=Column(String)
    message=Column(Text)
    created_at=Column(DateTime, default=datetime.utcnow)
    resolved=Column(Boolean, default=False)

class CollectionRun(Base):
    __tablename__="collection_runs"
    id=Column(Integer, primary_key=True)
    collector=Column(String)
    status=Column(String)
    last_run=Column(DateTime, default=datetime.utcnow)
    duration_ms=Column(Integer, default=0)
    resources_collected=Column(Integer, default=0)
    error=Column(Text, nullable=True)

# Extra tables for completeness (not all used in demo but schema exists)
class GithubWorkflow(Base):
    __tablename__="github_workflows"
    id=Column(Integer, primary_key=True)
    name=Column(String)
    repository=Column(String)
    runs=Column(Integer)
    runtime_minutes=Column(Float)
    failure_rate=Column(Float)
    estimated_cost=Column(Float)

class KubernetesCluster(Base):
    __tablename__="kubernetes_clusters"
    id=Column(Integer, primary_key=True)
    name=Column(String)
    status=Column(String)
    nodes=Column(Integer)
    pods=Column(Integer)

class DockerServer(Base):
    __tablename__="docker_servers"
    id=Column(Integer, primary_key=True)
    hostname=Column(String)
    status=Column(String)
    containers=Column(Integer)

