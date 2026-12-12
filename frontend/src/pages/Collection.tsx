import { useEffect, useState } from 'react'
import { fetchCollection } from '../services/api'
export default function Collection(){
  const [data,setData]=useState<any[]>([])
  useEffect(()=>{fetchCollection().then(setData)},[])
  return <div className="card"><h2>Collection Status</h2><table className="table"><thead><tr><th>Collector</th><th>Status</th><th>Last Run</th><th>Duration</th><th>Resources</th><th>Error</th></tr></thead><tbody>{data.map((c:any)=><tr key={c.collector}><td>{c.collector}</td><td>🟢 {c.status}</td><td>{new Date(c.last_run).toLocaleString()}</td><td>{c.duration_ms}ms</td><td>{c.resources_collected}</td><td>{c.error||'-'}</td></tr>)}</tbody></table><p className="muted">If provider fails, dashboard shows last successful collection and continues serving other providers (resilient).</p></div>
}
