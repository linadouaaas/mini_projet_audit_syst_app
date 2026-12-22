import { useState } from 'react'
import { useNavigate, useSearchParams } from 'react-router-dom'
import { api } from '../api'
import { useLoad } from '../hooks'
import { Card, Erreur, RunsTable } from '../components/ui'

const FRAMEWORKS = ['langgraph', 'crewai', 'llamaindex']

export default function Run() {
  const nav = useNavigate()
  const [params] = useSearchParams()
  const { data: configs } = useLoad(api.configs, [])
  const { data: runs } = useLoad(api.runs, [], 2000)
  const [config, setConfig] = useState(params.get('config') || '')
  const [framework, setFramework] = useState('langgraph')
  const [variante, setVariante] = useState('single')
  const [erreur, setErreur] = useState('')
  const choisie = config || (configs && configs[0]?.name) || ''
  const rag = variante === 'rag'

  const lancer = async () => {
    try {
      const { id } = await api.startRun({ framework: rag ? 'llamaindex' : framework, variante, config: choisie })
      nav(`/runs/${id}`)
    } catch (e) { setErreur(e.message) }
  }
  const lancerTous = async () => {
    try {
      for (const fw of FRAMEWORKS) await api.startRun({ framework: fw, variante, config: choisie })
      nav('/reports')
    } catch (e) { setErreur(e.message) }
  }
  const actives = (runs || []).filter((r) => r.status === 'queued' || r.status === 'running')
  return (
    <>
      <h1>Lancer un audit</h1>
      <Erreur message={erreur} />
      <Card title="Paramètres">
        <label>Configuration
          <select value={choisie} onChange={(e) => setConfig(e.target.value)}>
            {(configs || []).map((c) => <option key={c.name}>{c.name}</option>)}
          </select>
        </label>
        <label>Mode
          <select value={variante} onChange={(e) => setVariante(e.target.value)}>
            <option value="single">Agent unique (ReAct)</option>
            <option value="multi">Multi-agents (collecte, analyse, rapport)</option>
            <option value="rag">Agent avec RAG (LlamaIndex)</option>
          </select>
        </label>
        <label>Framework
          <select value={rag ? 'llamaindex' : framework} disabled={rag} onChange={(e) => setFramework(e.target.value)}>
            {FRAMEWORKS.map((f) => <option key={f}>{f}</option>)}
          </select>
        </label>
        <div className="row">
          <button className="btn primary" onClick={lancer} disabled={!choisie}>LANCER L'AUDIT</button>
          <button className="btn" onClick={lancerTous} disabled={!choisie || rag}>Lancer avec les 3 frameworks (l'un après l'autre)</button>
        </div>
        <p className="muted">Sur processeur, un audit peut durer plusieurs minutes. Vous pouvez quitter la page : l'exécution continue sur le serveur. Les exécutions se font une par une pour ne pas fausser les durées. Les durées affichées ici sont indicatives ; les chiffres officiels viennent du benchmark (page Comparaison).</p>
      </Card>
      <Card title="En cours et en attente"><RunsTable runs={actives} /></Card>
    </>
  )
}
