import { useState } from 'react'
import { api } from '../api'
import { useLoad } from '../hooks'
import AgentGraph, { NodePanel } from '../components/AgentGraph'
import { Card, Erreur } from '../components/ui'

export default function Architectures() {
  const { data, error } = useLoad(api.architectures, [])
  const [cle, setCle] = useState('langgraph/single')
  const [noeud, setNoeud] = useState(null)
  if (!data) return <><h1>Architectures</h1><Erreur message={error} /></>
  const graphe = data.find((g) => `${g.framework}/${g.variante}` === cle) || data[0]
  return (
    <>
      <h1>Architectures des agents</h1>
      <p className="muted">Chaque schéma correspond à un fichier Python du projet. Les nœuds s'allument en direct pendant un audit.</p>
      <div className="tabs">
        {data.map((g) => {
          const k = `${g.framework}/${g.variante}`
          return <button key={k} className={k === cle ? 'tab sel' : 'tab'} onClick={() => { setCle(k); setNoeud(null) }}>{g.framework} · {g.variante}</button>
        })}
      </div>
      <Card title={graphe.title}>
        <p>{graphe.mecanisme} <span className="muted">Fichier : <code>{graphe.file}</code></span></p>
        <div className="split-graph">
          <AgentGraph graph={graphe} selected={noeud} onSelect={setNoeud} />
          <NodePanel graph={graphe} id={noeud} />
        </div>
      </Card>
    </>
  )
}
