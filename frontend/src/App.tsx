import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import Overview from './pages/Overview'
import Costs from './pages/Costs'
import { Droplets, Volumes, LBs, DO } from './pages/Infra'
import { GithubActions, Workflows, Artifacts, Packages } from './pages/Github'
import Services, { DependencyMap } from './pages/Services'
import { Clusters, Nodes, Pods, Deployments } from './pages/K8s'
import Optimization from './pages/Optimization'
import Budgets from './pages/Budgets'
import Alerts from './pages/Alerts'
import Collection from './pages/Collection'
import Search from './pages/Search'

export default function App(){
  return <BrowserRouter>
    <Layout>
      <Routes>
        <Route path="/" element={<Overview/>} />
        <Route path="/costs" element={<Costs/>} />
        <Route path="/costs/providers" element={<Costs/>} />
        <Route path="/costs/services" element={<Costs/>} />
        <Route path="/costs/trends" element={<Costs/>} />
        <Route path="/budgets" element={<Budgets/>} />
        <Route path="/infra/do" element={<DO/>} />
        <Route path="/infra/droplets" element={<Droplets/>} />
        <Route path="/infra/volumes" element={<Volumes/>} />
        <Route path="/infra/lbs" element={<LBs/>} />
        <Route path="/github/actions" element={<GithubActions/>} />
        <Route path="/github/workflows" element={<Workflows/>} />
        <Route path="/github/artifacts" element={<Artifacts/>} />
        <Route path="/github/packages" element={<Packages/>} />
        <Route path="/services" element={<Services/>} />
        <Route path="/services/map" element={<DependencyMap/>} />
        <Route path="/k8s/clusters" element={<Clusters/>} />
        <Route path="/k8s/nodes" element={<Nodes/>} />
        <Route path="/k8s/pods" element={<Pods/>} />
        <Route path="/k8s/deployments" element={<Deployments/>} />
        <Route path="/optimization" element={<Optimization/>} />
        <Route path="/alerts" element={<Alerts/>} />
        <Route path="/collection" element={<Collection/>} />
        <Route path="/search" element={<Search/>} />
        <Route path="/settings" element={<div className="card"><h2>Settings</h2><p className="muted">Auth/RBAC, CORS, rate limiting, secret storage configured via ENV. Demo mode enabled.</p><pre style={{background:'#0f172a',color:'#e2e8f0',padding:12,borderRadius:8}}>DATABASE_URL=postgresql://...\nREDIS_URL=redis://...\nDIGITALOCEAN_TOKEN=...\nGITHUB_TOKEN=...</pre></div>} />
      </Routes>
    </Layout>
  </BrowserRouter>
}
