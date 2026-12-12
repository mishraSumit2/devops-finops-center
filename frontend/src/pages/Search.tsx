import { useSearchParams } from 'react-router-dom'
import { useEffect, useState } from 'react'
import { search } from '../services/api'
export default function Search(){
  const [params]=useSearchParams()
  const q=params.get('q')||''
  const [results,setResults]=useState<any[]>([])
  useEffect(()=>{ if(q) search(q).then(setResults)},[q])
  return <div className="card"><h2>Search: "{q}"</h2>{results.length===0? <p className="muted">No results</p>: <table className="table"><thead><tr><th>Type</th><th>Name</th><th>Details</th></tr></thead><tbody>{results.map((r:any,i:number)=><tr key={i}><td>{r.type}</td><td>{r.name}</td><td>{JSON.stringify(r)}</td></tr>)}</tbody></table>}</div>
}
