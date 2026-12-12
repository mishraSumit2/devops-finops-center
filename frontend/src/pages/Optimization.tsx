import { useEffect, useState } from 'react'
import { fetchOptimization } from '../services/api'
export default function Optimization(){
  const [data,setData]=useState<any[]>([])
  useEffect(()=>{fetchOptimization(1,20).then((res:any)=> setData(res.items ?? res))},[])
  const total=data.reduce((s,x)=>s+x.monthly_saving,0)
  return <div style={{display:'flex',flexDirection:'column',gap:14}}>
    <div className="kpi-grid"><div className="card"><div className="kpi-title">POTENTIAL MONTHLY SAVINGS</div><div className="kpi-value" style={{color:'#059669'}}>${total}/mo</div></div><div className="card"><div className="kpi-title">ANNUAL SAVINGS</div><div className="kpi-value">${total*12}/yr</div></div><div className="card"><div className="kpi-title">HIGH PRIORITY</div><div className="kpi-value">{data.filter(d=>d.severity==='high').length}</div></div><div className="card"><div className="kpi-title">RECOMMENDATIONS</div><div className="kpi-value">{data.length}</div></div></div>
    <div className="card"><h2>Recommendations</h2>{data.map((o:any)=><div key={o.id} className={`alert severity-${o.severity==='high'?'critical':'warning'}`}><div><strong>{o.title}</strong> • {o.resource}<div className="muted">{o.recommendation}</div></div><div style={{textAlign:'right'}}><div style={{fontWeight:800,color:'#059669'}}>${o.monthly_saving}/mo</div><div className="muted">${o.annual_saving}/yr</div></div></div>)}</div>
  </div>
}
