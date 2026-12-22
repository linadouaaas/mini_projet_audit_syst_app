import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { api } from '../api'
import { useLoad } from '../hooks'
import { Card, Erreur } from '../components/ui'

const Graphique = ({ titre, donnees, cle, couleur, domaine }) => (
  <Card title={titre}>
    <ResponsiveContainer width="100%" height={260}>
      <BarChart data={donnees}>
        <CartesianGrid stroke="#1e293b" />
        <XAxis dataKey="nom" stroke="#94a3b8" fontSize={11} />
        <YAxis stroke="#94a3b8" domain={domaine} />
        <Tooltip contentStyle={{ background: '#0f172a', border: '1px solid #334155' }} />
        <Bar dataKey={cle} fill={couleur} />
      </BarChart>
    </ResponsiveContainer>
  </Card>
)

export default function Comparison() {
  const nav = useNavigate()
  const { data, error } = useLoad(api.comparison, [], 10000)
  const [b, setB] = useState({ framework: 'langgraph', variante: 'single', repetitions: 3 })
  const [msg, setMsg] = useState('')
  const lignes = (data || []).map((r) => ({ ...r, nom: `${r.framework} · ${r.variante}` }))
  const lancer = async () => {
    try {
      const { id } = await api.startBenchmark({ ...b, framework: b.variante === 'rag' ? 'llamaindex' : b.framework, repetitions: Number(b.repetitions) })
      nav(`/runs/${id}`)
    } catch (e) { setMsg(e.message) }
  }
  return (
    <>
      <h1>Comparaison des frameworks</h1>
      <p className="muted">Chiffres calculés à partir de <code>results/mesures.csv</code> : uniquement les benchmarks officiels (toutes les configurations, plusieurs répétitions), pas les audits de démonstration.</p>
      <Erreur message={error || msg} />
      {lignes.length > 0 ? (
        <>
          <div className="grid2">
            <Graphique titre="Justesse (F1 moyen)" donnees={lignes} cle="f1" couleur="#60a5fa" domaine={[0, 1]} />
            <Graphique titre="Appel d'outil correct (part des essais)" donnees={lignes} cle="appel_outil_ok" couleur="#34d399" domaine={[0, 1]} />
            <Graphique titre="Durée médiane (secondes)" donnees={lignes} cle="duree_mediane" couleur="#fbbf24" />
            <Graphique titre="JSON final valide (part des essais)" donnees={lignes} cle="json_valide" couleur="#a78bfa" domaine={[0, 1]} />
          </div>
          <Card title="Tableau">
            <table>
              <thead><tr><th>Framework</th><th>Variante</th><th>Essais</th><th>F1</th><th>Précision</th><th>Rappel</th><th>Appel outil OK</th><th>JSON valide</th><th>Exceptions</th><th>Durée médiane (s)</th></tr></thead>
              <tbody>{lignes.map((r) => (
                <tr key={r.nom}><td>{r.framework}</td><td>{r.variante}</td><td>{r.essais}</td><td>{r.f1}</td><td>{r.precision}</td><td>{r.rappel}</td><td>{r.appel_outil_ok}</td><td>{r.json_valide}</td><td>{r.exceptions}</td><td>{r.duree_mediane}</td></tr>
              ))}</tbody>
            </table>
          </Card>
        </>
      ) : <Card><p className="muted">Pas encore de mesures. Lancez un benchmark ci-dessous.</p></Card>}
      <Card title="Lancer un benchmark officiel">
        <p className="muted">Exécute <code>bench.py</code> sur toutes les configurations, avec le nombre de répétitions choisi. Cela peut durer plusieurs heures : lancez-le pendant votre créneau réservé. Ne lancez rien d'autre en même temps.</p>
        <div className="row">
          <select value={b.variante} onChange={(e) => setB({ ...b, variante: e.target.value })}>
            <option value="single">Agent unique</option><option value="multi">Multi-agents</option><option value="rag">RAG</option>
          </select>
          <select value={b.variante === 'rag' ? 'llamaindex' : b.framework} disabled={b.variante === 'rag'} onChange={(e) => setB({ ...b, framework: e.target.value })}>
            <option>langgraph</option><option>crewai</option><option>llamaindex</option>
          </select>
          <input type="number" min="1" max="10" value={b.repetitions} onChange={(e) => setB({ ...b, repetitions: e.target.value })} style={{ width: 80 }} />
          <button className="btn primary" onClick={lancer}>Lancer le benchmark</button>
        </div>
      </Card>
    </>
  )
}
