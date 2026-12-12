export interface Overview {
  monthly_cost:number
  projected_cost:number
  daily_burn_rate:number
  potential_savings:number
  infrastructure_resources:number
  services:number
  healthy_services:number
  critical_issues:number
  monthly_cost_change_pct:number
  cost_by_provider:{provider:string,amount:number,cost_type:string}[]
  cost_by_service:{service:string,amount:number,cost_type:string}[]
  cost_type_note:string
}
