from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class OverviewResponse(BaseModel):
    monthly_cost: float
    projected_cost: float
    daily_burn_rate: float
    potential_savings: float
    infrastructure_resources: int
    services: int
    healthy_services: int
    critical_issues: int
    monthly_cost_change_pct: float
    cost_by_provider: List[dict]
    cost_by_service: List[dict]
    cost_type_note: str

class CostTrendPoint(BaseModel):
    date: str
    amount: float
    provider: Optional[str]=None

class BudgetSchema(BaseModel):
    id: int
    name: str
    scope: str
    amount: float
    used: float
    period: str
    pct: float
    status: str
    class Config:
        from_attributes=True
