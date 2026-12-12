import { useEffect, useState } from 'react'
import { fetchBudgets } from '../services/api'
export default function Budgets(){
  const [data,setData]=useState<any[]>([])
  useEffect(()=>{fetchBudgets().then(setData)},[])
  return <div style={{display:'flex',flexDirection:'column',gap:14}}><h2>Budgets</h2>{data.map((b:any)=><div key={b.id} className="card"><div className="flex" style={{justifyContent:'space-between'}}><strong>{b.name} • {b.scope}</strong><span>{b.used}/{b.amount} • {b.pct}%</span></div><div className="progress"><div style={{width:`${Math.min(100,b.pct)}%`, background: b.pct>=90?'#dc2626': b.pct>=75?'#f59e0b':'#2563eb'}}/></div><div className="muted">Thresholds: 50% info • 75% warning • 90% critical • 100% exceeded • Status: {b.status}</div></div>)}
  </div>
}
