import { NavLink, Route, Routes } from 'react-router-dom'
import { useLoad } from './hooks'
import { api, getDataset, setDataset } from './api'
import { useState } from 'react'
import Dashboard from './pages/Dashboard'
import Configs from './pages/Configs'
import Architectures from './pages/Architectures'
import Run from './pages/Run'
import RunDetail from './pages/RunDetail'
import Reports from './pages/Reports'
import Comparison from './pages/Comparison'
import Knowledge from './pages/Knowledge'


const NOMS = { opnsense: 'OPNsense (principal)', cisco: 'Cisco (pilote)', pfsense: 'pfSense', fortigate: 'FortiGate' }
const MENU = [
  ['/', 'Tableau de bord'], ['/configs', 'Configurations pare-feu'], ['/architectures', 'Architectures'],
  ['/run', 'Lancer un audit'], ['/reports', 'Rapports'], ['/comparison', 'Comparaison'], ['/knowledge', 'Base RAG'],
]

export default function App() {
  const [ds, setDs] = useState(getDataset())
  const { data: st } = useLoad(api.status, [ds], 5000)
  const choisir = (v) => { setDataset(v); setDs(v) }
  return (
    <div className="layout">
      <aside className="sidebar">
        <div className="logo">Firewall<br />AI Auditor</div>
        <label className="dsel">Jeu de données
          <select value={ds} onChange={(e) => choisir(e.target.value)}>
            {(st?.jeux || ['opnsense', 'cisco']).map((j) => (
              <option key={j} value={j}>{NOMS[j] || j}</option>
            ))}
          </select>
        </label>
        <nav>
          {MENU.map(([to, label]) => (
            <NavLink key={to} to={to} end={to === '/'}>{label}</NavLink>
          ))}
        </nav>
        <div className="sidefoot">
          <span className={`dot ${st?.ollama ? 'ok' : 'ko'}`} />
          {st ? (st.ollama ? 'Ollama connecté' : 'Ollama non joignable') : 'Connexion au serveur…'}
        </div>
      </aside>
      <main className="content" key={ds}>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/configs" element={<Configs />} />
          <Route path="/architectures" element={<Architectures />} />
          <Route path="/run" element={<Run />} />
          <Route path="/runs/:id" element={<RunDetail />} />
          <Route path="/reports" element={<Reports />} />
          <Route path="/comparison" element={<Comparison />} />
          <Route path="/knowledge" element={<Knowledge />} />
        </Routes>
      </main>
    </div>
  )
}
