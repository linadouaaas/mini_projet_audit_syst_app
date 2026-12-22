import { Link } from 'react-router-dom'
import { api } from '../api'
import { fmtDate, fmtDuree, useLoad } from '../hooks'
import { Badge, Card, Erreur } from '../components/ui'

export default function Reports() {
  const { data, error } = useLoad(api.runs, [], 3000)
  return (
    <>
      <h1>Rapports et historique</h1>
      <Erreur message={error} />
      <Card>
        <table>
          <thead><tr><th>ID</th><th>Date</th><th>Type</th><th>Framework</th><th>Variante</th><th>Configuration</th><th>Statut</th><th>F1</th><th>Durée</th></tr></thead>
          <tbody>
            {(data || []).map((r) => (
              <tr key={r.id}>
                <td><Link to={`/runs/${r.id}`}>{r.id}</Link></td>
                <td>{fmtDate(r.created)}</td>
                <td>{r.kind === 'benchmark' ? 'Benchmark' : 'Audit'}</td>
                <td>{r.framework}</td><td>{r.variante}</td><td>{r.config || 'toutes'}</td>
                <td><Badge status={r.status} /></td>
                <td>{r.score ? JSON.parse(r.score).f1 ?? '' : ''}</td>
                <td>{fmtDuree(r.duration)}</td>
              </tr>
            ))}
            {data && !data.length && <tr><td colSpan="9" className="muted">Aucune exécution.</td></tr>}
          </tbody>
        </table>
      </Card>
    </>
  )
}
