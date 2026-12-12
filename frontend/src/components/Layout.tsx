import { useState } from 'react'
import { NavLink, useNavigate } from 'react-router-dom'
import './layout.css'

const nav = [
  { label:'Overview', path:'/', icon:'◎' },
  { label:'Costs', children:[
    {label:'Cost Overview', path:'/costs'},
    {label:'Providers', path:'/costs/providers'},
    {label:'Services', path:'/costs/services'},
    {label:'Cost Trends', path:'/costs/trends'},
    {label:'Budgets', path:'/budgets'},
  ]},
  { label:'Infrastructure', children:[
    {label:'DigitalOcean', path:'/infra/do'},
    {label:'Droplets', path:'/infra/droplets'},
    {label:'Volumes', path:'/infra/volumes'},
    {label:'Load Balancers', path:'/infra/lbs'},
  ]},
  { label:'CI/CD', children:[
    {label:'GitHub Actions', path:'/github/actions'},
    {label:'Workflows', path:'/github/workflows'},
    {label:'Artifacts', path:'/github/artifacts'},
    {label:'Packages', path:'/github/packages'},
  ]},
  { label:'Services', children:[
    {label:'Service Catalog', path:'/services'},
    {label:'Dependency Map', path:'/services/map'},
  ]},
  { label:'Kubernetes', children:[
    {label:'Clusters', path:'/k8s/clusters'},
    {label:'Nodes', path:'/k8s/nodes'},
    {label:'Pods', path:'/k8s/pods'},
    {label:'Deployments', path:'/k8s/deployments'},
  ]},
  { label:'Optimization', children:[
    {label:'Recommendations', path:'/optimization'},
  ]},
  { label:'Alerts', path:'/alerts', icon:'⚠' },
  { label:'Collection Status', path:'/collection', icon:'●' },
  { label:'Settings', path:'/settings', icon:'⚙' },
]

export default function Layout({children}:{children:React.ReactNode}){
  const [q,setQ]=useState('')
  const nav2=useNavigate()
  const onSearch=(e:any)=>{e.preventDefault(); if(q) nav2(`/search?q=${encodeURIComponent(q)}`)}
  return <div className="layout">
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">⬡</div>
        <div><div className="brand-title">DEVOPS FINOPS</div><div className="brand-sub">CENTER</div></div>
      </div>
      <div className="env-pill" style={{background:'#dcfce7',color:'#166534'}}>LIVE • DEMO OFF • 14 droplets • 50 pods</div>
      <nav className="nav">
        {nav.map((s,i)=> s.children ? <div key={i} className="nav-section">
          <div className="nav-section-title">{s.label}</div>
          {s.children.map(c=> <NavLink key={c.path} to={c.path} className={({isActive})=> isActive? 'nav-link active':'nav-link'}>{c.label}</NavLink>)}
        </div> : <NavLink key={s.path} to={s.path!} className={({isActive})=> isActive? 'nav-link active single':'nav-link single'}><span>{s.icon}</span> {s.label}</NavLink>)}
      </nav>
    </aside>
    <div className="main">
      <header className="topbar">
        <form onSubmit={onSearch} className="search">
          <input placeholder="Search service, droplet, pod, workflow…" value={q} onChange={e=>setQ(e.target.value)} />
        </form>
        <div className="topbar-right">
          <select defaultValue="all"><option value="all">All Environments</option><option>PROD</option><option>UAT</option><option>DEV</option></select>
          <select defaultValue="30d"><option>7 days</option><option>30 days</option><option>90 days</option></select>
          <div className="avatar">DE</div>
        </div>
      </header>
      <div className="content">{children}</div>
    </div>
  </div>
}
