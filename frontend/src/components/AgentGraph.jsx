import { Background, Controls, MarkerType, ReactFlow } from '@xyflow/react'
import '@xyflow/react/dist/style.css'

const COULEURS = {
  idle: ['#1c2536', '#334155'],
  running: ['#4a3a0a', '#fbbf24'],
  done: ['#0f3a2c', '#34d399'],
  error: ['#4a1620', '#f87171'],
}

// Schéma interactif : la couleur de chaque nœud suit l'exécution réelle.
export default function AgentGraph({ graph, statuses = {}, selected, onSelect }) {
  const nodes = graph.nodes.map((n) => {
    const etat = statuses[n.id] || 'idle'
    const [fond, bord] = COULEURS[etat]
    return {
      id: n.id, position: { x: n.x, y: n.y }, data: { label: n.label },
      style: {
        background: fond, border: `2px solid ${bord}`, color: '#e5e7eb', borderRadius: 10, padding: 10,
        width: 180, fontSize: 13, boxShadow: etat === 'running' ? `0 0 18px ${bord}` : 'none',
        outline: selected === n.id ? '2px solid #60a5fa' : 'none',
      },
    }
  })
  const edges = graph.edges.map((e) => ({
    id: e.id, source: e.source, target: e.target, label: e.label,
    animated: statuses[e.target] === 'running',
    markerEnd: { type: MarkerType.ArrowClosed },
    style: { stroke: '#64748b' }, labelStyle: { fill: '#94a3b8', fontSize: 11 }, labelBgStyle: { fill: '#0b1220' },
  }))
  return (
    <div className="graph">
      <ReactFlow
        nodes={nodes} edges={edges} fitView nodesDraggable={false} nodesConnectable={false}
        onNodeClick={(_, n) => onSelect && onSelect(n.id)}
      >
        <Background color="#1e293b" />
        <Controls showInteractive={false} />
      </ReactFlow>
    </div>
  )
}

export function NodePanel({ graph, id, times, status }) {
  const n = graph.nodes.find((x) => x.id === id)
  if (!n) return <p className="muted">Cliquez sur un nœud du schéma pour voir son rôle et le code Python qui l'implémente.</p>
  const t = times && times[id]
  return (
    <div className="nodepanel">
      <h4>{n.label}</h4>
      <p>{n.description}</p>
      <dl>
        {n.file && <><dt>Fichier Python</dt><dd><code>{n.file}</code></dd></>}
        {n.function && <><dt>Fonction</dt><dd><code>{n.function}</code></dd></>}
        {n.input && <><dt>Entrée</dt><dd>{n.input}</dd></>}
        {n.output && <><dt>Sortie</dt><dd>{n.output}</dd></>}
        {status && <><dt>État</dt><dd>{status}</dd></>}
        {t && t.end && <><dt>Durée</dt><dd>{(t.end - t.start).toFixed(1)} s</dd></>}
      </dl>
    </div>
  )
}
