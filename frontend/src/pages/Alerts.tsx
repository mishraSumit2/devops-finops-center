import { useEffect, useState } from 'react'
import { fetchAlerts } from '../services/api'
export default function Alerts(){
  const [data,setData]=useState<any[]>([])
  useEffect(()=>{fetchAlerts(1,20).then((res:any)=> setData(res.items ?? res))},[])
  return <div className="card"><h2>Alerts & Anomalies</h2>{data.map((a:any)=><div key={a.id} className={`alert severity-${a.severity==='critical'?'critical': a.severity==='warning'?'warning':'info'}`}><div><strong>{a.title}</strong><div className="muted">{a.message} • {a.type}</div></div><span className="chip">{new Date(a.created_at).toLocaleString()}</span></div>)}</div>
}
