import { useEffect, useState } from 'react'
import { fetchServices } from '../services/api'
export default function Services(){
  const [data,setData]=useState<any[]>([])
  const [env,setEnv]=useState('all')
  const [q,setQ]=useState('')
  useEffect(()=>{fetchServices().then(setData)},[])
  let filtered=data
  if(env!=='all') filtered=filtered.filter(s=>s.environment===env)
  if(q) filtered=filtered.filter(s=>s.name.toLowerCase().includes(q.toLowerCase()))
  return <div style={{display:'flex',flexDirection:'column',gap:14}}>
    <div className="flex" style={{justifyContent:'space-between'}}><h2>Service Catalog • {filtered.length} services</h2><div className="flex"><input placeholder="filter name" value={q} onChange={e=>setQ(e.target.value)} style={{padding:'8px',border:'1px solid #e2e8f0',borderRadius:8}}/><select value={env} onChange={e=>setEnv(e.target.value)}><option value="all">All Envs</option><option>PROD</option><option>UAT</option><option>DEV</option></select></div></div>
    <div className="card" style={{overflow:'auto'}}><table className="table"><thead><tr><th>Name</th><th>Env</th><th>Type</th><th>Version</th><th>Status</th><th>CPU</th><th>Mem</th><th>Cost</th><th>Last Deploy</th></tr></thead><tbody>{filtered.map((s:any)=><tr key={s.id}><td>{s.name}</td><td>{s.environment}</td><td>{s.type}</td><td>{s.version}</td><td><span className={`badge badge-${s.status}`}>{s.status}</span></td><td>{s.cpu}%</td><td>{s.memory}%</td><td>${s.infrastructure_cost}</td><td>{s.last_deployment}</td></tr>)}</tbody></table></div>
  </div>
}
export function DependencyMap(){
  return <div className="card"><h2>Service Dependency Map</h2><div style={{display:'flex',flexDirection:'column',alignItems:'center',gap:8,padding:20}}>
    <div className="chip">Internet</div>
    <div>↓</div>
    <div className="card" style={{padding:'8px 16px'}}>Load Balancer</div>
    <div>↓</div>
    <div className="card" style={{padding:'8px 16px',background:'#dbeafe'}}>APISIX (healthy)</div>
    <div style={{display:'flex',gap:40}}><div style={{textAlign:'center'}}><div>→ Authentication</div><div className="card">Keycloak</div></div><div style={{textAlign:'center'}}><div>→ Backend</div><div className="card">remcash-backend</div><div style={{display:'flex',gap:10,marginTop:8}}><div className="card">PostgreSQL</div><div className="card">Redis</div></div><div>↓ Kafka → Consumers</div></div></div>
    <p className="muted">Click nodes (demo) – interactive map would show health, dependencies, cost, events.</p>
  </div></div>
}
