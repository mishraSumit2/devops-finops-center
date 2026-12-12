import { useEffect, useState } from 'react'
import { fetchOverview, fetchTrends, fetchOptimization, fetchAlerts, fetchEnvironments } from '../services/api'
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer, PieChart, Pie, Cell, BarChart, Bar } from 'recharts'

export default function Overview(){
  const [data,setData]=useState<any>(null)
  const [trends,setTrends]=useState<any>(null)
  const [opt,setOpt]=useState<any>(null)
  const [alerts,setAlerts]=useState<any[]>([])
  const [envs,setEnvs]=useState<any[]>([])
  const [days,setDays]=useState(30)
  useEffect(()=>{
    fetchOverview().then(setData)
    fetchTrends(days).then(setTrends)
    fetchOptimization(1,10).then((res:any)=> setOpt(res.items ?? res))
    fetchAlerts(1,10).then((res:any)=> setAlerts(res.items ?? res))
    fetchEnvironments().then(setEnvs)
  },[days])
  if(!data) return <div className="card"><div className="skeleton"/></div>
  const COLORS=['#2563eb','#10b981','#f59e0b','#64748b']
  return <div style={{display:'flex',flexDirection:'column',gap:14}}>
    <div className="flex" style={{justifyContent:'space-between'}}>
      <h2 style={{margin:0}}>Overview • <span style={{color:'#64748b',fontWeight:400}}>Actual vs Allocated costs clearly labeled</span></h2>
      <span className="chip" style={{background: data.demo_mode ? "#fef9c3" : "#dcfce7", color: data.demo_mode ? "#854d0e" : "#166534"}}>{data.demo_mode ? "Demo Data" : "Live"} • {data.cost_type_note}</span>
    </div>
    <div className="kpi-grid">
      <div className="card"><div className="kpi-title">MONTHLY COST <span className="cost-type">ACTUAL</span></div><div className="kpi-value">${data.monthly_cost}</div><div className="kpi-trend up">+{data.monthly_cost_change_pct}% vs last month</div><div className="kpi-sub">Provider invoices</div></div>
      <div className="card"><div className="kpi-title">PROJECTED COST</div><div className="kpi-value">${data.projected_cost}</div><div className="kpi-sub">Expected month-end • Estimated</div></div>
      <div className="card"><div className="kpi-title">DAILY BURN RATE</div><div className="kpi-value">${data.daily_burn_rate}</div><div className="kpi-sub">Avg last 7 days</div></div>
      <div className="card" style={{borderLeft:'4px solid #10b981'}}><div className="kpi-title">POTENTIAL SAVINGS</div><div className="kpi-value" style={{color:'#059669'}}>${data.potential_savings}/mo</div><div className="kpi-sub">$1,584/year • {opt?.length||7} recommendations</div></div>
      <div className="card"><div className="kpi-title">INFRASTRUCTURE RESOURCES</div><div className="kpi-value">{data.infrastructure_resources}</div><div className="kpi-sub">Across 3 providers</div></div>
      <div className="card"><div className="kpi-title">SERVICES</div><div className="kpi-value">{data.services}</div><div className="kpi-sub">{data.healthy_services} healthy • {data.services-data.healthy_services} issues</div></div>
      <div className="card"><div className="kpi-title">HEALTHY SERVICES</div><div className="kpi-value" style={{color:'#059669'}}>{data.healthy_services}</div><div className="kpi-sub">{Math.round(data.healthy_services/data.services*100)}% healthy</div></div>
      <div className="card" style={{borderLeft:'4px solid #dc2626'}}><div className="kpi-title">CRITICAL ISSUES</div><div className="kpi-value" style={{color:'#dc2626'}}>{data.critical_issues}</div><div className="kpi-sub">{alerts.filter(a=>a.severity==='critical').length} critical alerts</div></div>
    </div>

    <div className="grid2">
      <div className="card">
        <h3>Cost by Provider (Actual)</h3>
        <div style={{height:220}}>
          <ResponsiveContainer width="100%" height="100%"><PieChart><Pie data={data.cost_by_provider} dataKey="amount" nameKey="provider" cx="50%" cy="50%" outerRadius={80} label>{data.cost_by_provider.map((_:any,i:number)=><Cell key={i} fill={COLORS[i%COLORS.length]} />)}</Pie><Tooltip/></PieChart></ResponsiveContainer>
        </div>
        <table className="table"><thead><tr><th>Provider</th><th>Amount</th><th>Type</th></tr></thead><tbody>{data.cost_by_provider.map((p:any)=><tr key={p.provider}><td>{p.provider}</td><td>${p.amount}</td><td><span className="chip">{p.cost_type}</span></td></tr>)}</tbody></table>
      </div>
      <div className="card">
        <h3>Cost by Service (Allocated where estimated)</h3>
        <div style={{height:220}}>
          <ResponsiveContainer width="100%" height="100%"><BarChart data={data.cost_by_service}><XAxis dataKey="service" hide/><YAxis/><Tooltip/><Bar dataKey="amount" fill="#2563eb" radius={[6,6,0,0]} /></BarChart></ResponsiveContainer>
        </div>
        <div style={{maxHeight:180,overflow:'auto'}}><table className="table"><thead><tr><th>Service</th><th>Cost</th></tr></thead><tbody>{data.cost_by_service.map((s:any)=><tr key={s.service}><td>{s.service}</td><td>${s.amount}</td></tr>)}</tbody></table></div>
      </div>
    </div>

    <div className="card">
      <div className="flex" style={{justifyContent:'space-between'}}><h3>Cost Trends • Actual Daily Cost</h3><div className="flex">{[7,30,90].map(d=><button key={d} className={days===d? 'btn btn-primary':'btn'} onClick={()=>setDays(d)}>{d}d</button>)}</div></div>
      <div style={{height:240}}>
        <ResponsiveContainer width="100%" height="100%"><AreaChart data={trends?.current||[]}><XAxis dataKey="date" tick={{fontSize:10}}/><YAxis/><Tooltip/><Area type="monotone" dataKey="amount" stroke="#2563eb" fill="#dbeafe" /><Area type="monotone" dataKey="amount" data={trends?.previous} stroke="#94a3b8" strokeDasharray="4 4" fill="transparent" /></AreaChart></ResponsiveContainer>
      </div>
      <div className="muted">Blue = current, dashed = previous period • Total current ${trends?.total_current} vs previous ${trends?.total_previous}</div>
    </div>

    <div className="grid2">
      <div className="card">
        <h3>Environments</h3>
        <div style={{display:'flex',flexDirection:'column',gap:8}}>
          {envs.map((e:any)=><div key={e.name} className="card" style={{padding:12,background:'#f8fafc'}}><div className="flex" style={{justifyContent:'space-between'}}><strong>{e.name}</strong><span>${e.monthly_cost}/mo</span></div><div className="muted">{e.services} services • {e.healthy} healthy • {e.warning} warning • {e.critical} critical</div><div className="progress"><div style={{width:`${Math.min(100, e.monthly_cost/5)}%`}}/></div></div>)}
        </div>
      </div>
      <div className="card">
        <h3>Recent Alerts</h3>
        {alerts.slice(0,5).map((a:any)=><div key={a.id} className={`alert severity-${a.severity}`}><div><strong>{a.title}</strong><div className="muted">{a.message}</div></div><span className="chip">{a.severity}</span></div>)}
        <a href="/alerts" className="muted">View all alerts →</a>
      </div>
    </div>

    {opt && Array.isArray(opt) && <div className="card"><h3>Top Savings Opportunities • ${opt.reduce((s:any,x:any)=>s+(x.monthly_saving||0),0)}/mo potential</h3><table className="table"><thead><tr><th>Title</th><th>Resource</th><th>Saving</th><th>Severity</th></tr></thead><tbody>{opt.slice(0,4).map((o:any)=><tr key={o.id}><td>{o.title}</td><td>{o.resource}</td><td>${o.monthly_saving}/mo</td><td><span className={`badge badge-${o.severity==='high'?'critical':'warning'}`}>{o.severity}</span></td></tr>)}</tbody></table></div>}
  </div>
}
