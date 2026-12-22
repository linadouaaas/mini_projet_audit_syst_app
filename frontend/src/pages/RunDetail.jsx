import { useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { api } from '../api'
import { fmtDate, fmtDuree, nodeStatuses, useLoad, useRunEvents } from '../hooks'
import AgentGraph, { NodePanel } from '../components/AgentGraph'
import { Badge, Card, Erreur, Stat } from '../components/ui'

// Phrase lisible pour chaque événement réel
function decrire(e) {
  const d = e.data
  switch (e.type) {
    case 'queued': return 'Mise en file d\'attente'
    case 'start': return `Démarrage : ${d.framework} / ${d.variante} / ${d.config} (modèle ${d.model}, jeu ${d.dataset || '?'}, prompts ${d.prompts || '?'})`
    case 'phase': return d.summary
    case 'node': return `Agent « ${d.name} » : ${d.status === 'start' ? 'début' : 'fin'}`
    case 'tool_call': return `Appel d'outil ${d.tool}(${Object.values(d.args || {}).join(', ')})`
    case 'tool_result': return `Résultat de ${d.tool} : ${d.summary}`
    case 'error': return `Erreur : ${d.message}`
    default: return e.type
  }
}

function Resultats({ run }) {
  const s = run.score
  if (!s) return null
  const liste = (titre, items, classe) => items?.length > 0 && (
    <div><h4 className={classe}>{titre} ({items.length})</h4>
      <ul>{items.map((t) => <li key={t}><code>{t}</code></li>)}</ul></div>
  )
  return (
    <Card title="Résultat de l'audit">
      <div className="grid4">
        <Stat label="F1" value={s.f1 ?? 'n/a'} hint={s.verite_terrain ? `précision ${s.precision}, rappel ${s.rappel}` : 'pas de vérité terrain : voir truth/LISEZMOI.md'} />
        <Stat label="Appel d'outil" value={s.appel_outil_ok ? 'Correct' : 'Incorrect'} hint={`${s.nb_appels_outil} appel(s)`} />
        <Stat label="JSON final" value={s.json_valide ? 'Valide' : 'Absent'} hint={`${s.nb_annoncees ?? 0} erreur(s) annoncée(s)`} />
        <Stat label="Durée" value={fmtDuree(run.duration)} />
        {s.element_ok !== '' && s.element_ok !== undefined && <Stat label="Bonne section XML" value={s.element_ok} />}
        {s.gravite_ok !== '' && s.gravite_ok !== undefined && <Stat label="Bonne gravité" value={s.gravite_ok} />}
        {s.bp_ok !== '' && s.bp_ok !== undefined && <Stat label="Bonne fiche citée (RAG)" value={s.bp_ok} />}
      </div>
      {s.verite_terrain && (
        <div className="grid3">
          {liste('Trouvées', s.correctes, 'ok')}
          {liste('Manquées', s.manquantes, 'ko')}
          {liste('En trop', s.en_trop, 'ko')}
        </div>
      )}
    </Card>
  )
}

export default function RunDetail() {
  const { id } = useParams()
  const { events, ended } = useRunEvents(id)
  const { data: run, error } = useLoad(() => api.run(id), [id, ended], ended ? 0 : 2000)
  const { data: archi } = useLoad(api.architectures, [])
  const [noeud, setNoeud] = useState(null)
  const [brut, setBrut] = useState(false)
  if (error) return <Erreur message={error} />
  if (!run) return <p className="muted">Chargement…</p>
  const { status, times } = nodeStatuses(events, run.status)
  const graphe = archi?.find((g) => g.framework === run.framework && g.variante === run.variante)
  // Le même début d'agent peut être signalé deux fois (lancement + framework) : on n'affiche qu'un seul des deux
  const etapes = events.filter((e) => e.type !== 'log').filter((e, i, tous) =>
    !(e.type === 'node' && e.data.status === 'start' &&
      tous.slice(0, i).reverse().find((x) => x.type === 'node' && x.data.name === e.data.name)?.data.status === 'start'))
  const logs = events.filter((e) => e.type === 'log')
  const t0 = events[0]?.ts
  const actif = run.status === 'queued' || run.status === 'running'
  return (
    <>
      <div className="row">
        <h1>{run.id} <Badge status={run.status} /></h1>
        {actif && <button className="btn danger" onClick={() => api.cancel(id)}>Annuler</button>}
      </div>
      <p className="muted">
        jeu {run.dataset} · {run.kind === 'benchmark' ? 'Benchmark' : 'Audit'} · {run.framework} · {run.variante} · {run.config || 'toutes les configurations'} · modèle {run.model} · créé le {fmtDate(run.created)}
      </p>
      {run.error && <Erreur message={run.error} />}
      {run.status === 'queued' && <p className="muted">En attente : une autre exécution est en cours.</p>}

      {run.kind === 'audit' && graphe && (
        <Card title="Exécution en direct">
          <div className="split-graph">
            <AgentGraph graph={graphe} statuses={status} selected={noeud} onSelect={setNoeud} />
            <NodePanel graph={graphe} id={noeud} times={times} status={status[noeud]} />
          </div>
        </Card>
      )}

      <Card title="Étapes réelles">
        <ol className="steps">
          {etapes.map((e) => (
            <li key={e.id} className={e.type === 'error' ? 'err' : ''}>
              <span className="t">+{(e.ts - t0).toFixed(1)} s</span> {decrire(e)}
              {e.type === 'tool_result' && e.data.docs && <ul>{e.data.docs.map((d, i) => <li key={i} className="doc">{d}</li>)}</ul>}
            </li>
          ))}
          {!etapes.length && <li className="muted">Aucun événement pour l'instant.</li>}
          {actif && <li className="muted">… en attente de la suite (le modèle travaille)</li>}
        </ol>
        {logs.length > 0 && (
          <>
            <button className="btn small" onClick={() => setBrut(!brut)}>{brut ? 'Masquer' : 'Afficher'} le journal brut ({logs.length})</button>
            {brut && <pre className="code">{logs.map((l) => l.data.line).join('\n')}</pre>}
          </>
        )}
      </Card>

      <Resultats run={run} />

      {run.report && (
        <Card title="Rapport de l'agent">
          <pre className="report">{run.report}</pre>
        </Card>
      )}
      {run.kind === 'benchmark' && run.status === 'done' && (
        <p>Résultats ajoutés à <code>results/mesures.csv</code>. <Link to="/comparison">Voir la comparaison</Link></p>
      )}
    </>
  )
}
