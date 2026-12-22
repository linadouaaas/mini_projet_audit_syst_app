import { useEffect, useState } from 'react'

// Charge des données, et les recharge toutes les `refreshMs` millisecondes si demandé.
export function useLoad(fn, deps = [], refreshMs = 0) {
  const [state, setState] = useState({ data: null, error: null, loading: true })
  useEffect(() => {
    let vivant = true
    const charger = () =>
      fn()
        .then((data) => vivant && setState({ data, error: null, loading: false }))
        .catch((e) => vivant && setState((s) => ({ ...s, error: e.message, loading: false })))
    charger()
    const t = refreshMs ? setInterval(charger, refreshMs) : null
    return () => { vivant = false; if (t) clearInterval(t) }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps)
  return state
}

// Reçoit en direct les événements réels d'une exécution (Server-Sent Events).
export function useRunEvents(id) {
  const [events, setEvents] = useState([])
  const [ended, setEnded] = useState(false)
  useEffect(() => {
    setEvents([]); setEnded(false)
    const es = new EventSource(`/api/runs/${id}/events`)
    es.onmessage = (m) => {
      const e = JSON.parse(m.data)
      setEvents((prev) => (prev.some((x) => x.id === e.id) ? prev : [...prev, e]))
    }
    es.addEventListener('end', () => { setEnded(true); es.close() })
    return () => es.close()
  }, [id])
  return { events, ended }
}

// Transforme les événements en état de chaque nœud du schéma.
export function nodeStatuses(events, runStatus) {
  const status = {}, times = {}
  const outil = (t) => (t === 'decouper_regles' ? 'tool_parser' : 'tool_rag')
  const debut = (id, ts) => { status[id] = 'running'; times[id] = { start: ts } }
  const fin = (id, ts, ok = true) => { status[id] = ok ? 'done' : 'error'; if (times[id]) times[id].end = ts }
  for (const e of events) {
    const d = e.data
    if (e.type === 'node') (d.status === 'start' ? debut : fin)(d.name, e.ts)
    if (e.type === 'tool_call') { debut(outil(d.tool), e.ts); if (d.tool !== 'decouper_regles') debut('corpus', e.ts) }
    if (e.type === 'tool_result') { fin(outil(d.tool), e.ts, d.ok); if (d.tool !== 'decouper_regles') fin('corpus', e.ts) }
  }
  if (events.length) status.start = 'done'
  const termine = ['done', 'failed', 'cancelled'].includes(runStatus)
  for (const k of Object.keys(status)) {
    if (status[k] === 'running' && termine) status[k] = runStatus === 'done' ? 'done' : 'error'
  }
  if (runStatus === 'done') status.end = 'done'
  return { status, times }
}

export const fmtDate = (ts) => (ts ? new Date(ts * 1000).toLocaleString('fr-FR') : '')
export const fmtDuree = (s) => (s == null ? '' : s >= 60 ? `${Math.floor(s / 60)} min ${Math.round(s % 60)} s` : `${s.toFixed(1)} s`)
