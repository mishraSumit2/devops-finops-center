import { useEffect, useState } from 'react'
import { fetchOverview, fetchTrends } from '../services/api'
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, BarChart, Bar, AreaChart, Area } from 'recharts'
export default function Costs(){
  const [data,setData]=useState<any>(null)
  const [trends,setTrends]=useState<any>(null)
  const [tab,setTab]=useState<'daily'|'weekly'|'monthly'>('daily')
  const [days,setDays]=useState(30)
  useEffect(()=>{fetchOverview().then(setData); fetchTrends(days).then(setTrends)},[days])
  if(!data) return <div>loading…</div>
  return <div style={{display:'flex',flexDirection:'column',gap:14}}>
    <h2>Cost Overview • Live DO $ {data.cost_by_provider?.find((p:any)=>p.provider==="DigitalOcean")?.amount} + GitHub $ {data.cost_by_provider?.find((p:any)=>p.provider==="GitHub")?.amount}</h2>
    <div className="muted">{data.cost_type_note}</div>
    <div className="kpi-grid">
      <div className="card"><div className="kpi-title">MONTHLY COST</div><div className="kpi-value">${data.monthly_cost}</div><div className="kpi-sub">Live: DO + GitHub latest month</div></div>
      <div className="card"><div className="kpi-title">DAILY BURN</div><div className="kpi-value">${data.daily_burn_rate}</div><div className="kpi-sub">DO ${trends?.do_daily} + GitHub ${trends?.github_daily}</div></div>
      <div className="card"><div className="kpi-title">PROJECTED</div><div className="kpi-value">${data.projected_cost}</div><div className="kpi-sub">Month-end</div></div>
      <div className="card"><div className="kpi-title">GITHUB YTD</div><div className="kpi-value">${data.github_ytd}</div><div className="kpi-sub">Jan-Sep net</div></div>
    </div>
    <div className="card">
      <div className="flex" style={{justifyContent:'space-between'}}>
        <h3>Cost Trends • {tab} classification • {trends?.classification||'daily'}</h3>
        <div className="flex">
          <select value={tab} onChange={e=>setTab(e.target.value as any)}><option value="daily">Daily</option><option value="weekly">Weekly</option><option value="monthly">Monthly</option></select>
          <select value={days} onChange={e=>{setDays(parseInt(e.target.value));}}><option value={7}>7d</option><option value={30}>30d</option><option value={90}>90d</option></select>
        </div>
      </div>
      {tab==='daily' && <div style={{height:260}}><ResponsiveContainer width="100%" height="100%"><AreaChart data={trends?.current}><XAxis dataKey="date" tick={{fontSize:10}}/><YAxis/><Tooltip/><Area type="monotone" dataKey="amount" stroke="#2563eb" fill="#dbeafe" name="Total"/><Area type="monotone" dataKey="do" stroke="#10b981" fill="transparent" name="DO"/><Area type="monotone" dataKey="github" stroke="#f59e0b" fill="transparent" name="GitHub"/></AreaChart></ResponsiveContainer></div>}
      {tab==='weekly' && <div style={{height:260}}><ResponsiveContainer width="100%" height="100%"><BarChart data={trends?.weekly}><XAxis dataKey="week"/><YAxis/><Tooltip/><Bar dataKey="amount" fill="#2563eb"/></BarChart></ResponsiveContainer></div>}
      {tab==='monthly' && <div style={{height:260}}><ResponsiveContainer width="100%" height="100%"><BarChart data={trends?.monthly}><XAxis dataKey="month"/><YAxis/><Tooltip/><Bar dataKey="github" stackId="a" fill="#f59e0b" name="GitHub"/><Bar dataKey="do" stackId="a" fill="#10b981" name="DO"/></BarChart></ResponsiveContainer></div>}
      <div className="muted">Daily: DO $ {trends?.do_daily}/d + GitHub $ {trends?.github_daily}/d • Weekly: 7d sum • Monthly: GitHub billing by month + DO fixed $587.7</div>
      {trends?.current && <table className="table"><thead><tr><th>Date</th><th>Total</th><th>DO</th><th>GitHub</th></tr></thead><tbody>{trends.current.slice(-7).map((r:any)=><tr key={r.date}><td>{r.date}</td><td>${r.amount}</td><td>${r.do}</td><td>${r.github}</td></tr>)}</tbody></table>}
    </div>
    <div className="grid2">
      <div className="card"><h3>By Provider (Live Actual)</h3><ResponsiveContainer width="100%" height={200}><BarChart data={data.cost_by_provider}><XAxis dataKey="provider"/><YAxis/><Tooltip/><Bar dataKey="amount" fill="#0ea5e9"/></BarChart></ResponsiveContainer><table className="table"><thead><tr><th>Provider</th><th>Amount</th><th>Type</th></tr></thead><tbody>{data.cost_by_provider.map((p:any)=><tr key={p.provider}><td>{p.provider}</td><td>${p.amount}</td><td>{p.cost_type}</td></tr>)}</tbody></table></div>
      <div className="card"><h3>By Service (Live Actual)</h3><ResponsiveContainer width="100%" height={200}><BarChart data={data.cost_by_service}><XAxis dataKey="service" hide/><YAxis/><Tooltip/><Bar dataKey="amount" fill="#10b981"/></BarChart></ResponsiveContainer><table className="table"><thead><tr><th>Service</th><th>Amount</th><th>Type</th></tr></thead><tbody>{data.cost_by_service.map((s:any)=><tr key={s.service}><td>{s.service}</td><td>${s.amount}</td><td>{s.cost_type}</td></tr>)}</tbody></table></div>
    </div>
    <div className="card"><h3>GitHub Billing by Month</h3><table className="table"><thead><tr><th>Month</th><th>GitHub</th><th>DO</th><th>Total</th></tr></thead><tbody>{trends?.monthly?.map((m:any)=><tr key={m.month}><td>{m.month}</td><td>${m.github}</td><td>${m.do}</td><td>${m.total}</td></tr>)}</tbody></table></div>
  </div>
}
