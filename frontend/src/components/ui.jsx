import { Link } from 'react-router-dom'

const LIBELLES = { queued: 'En attente', running: 'En cours', done: 'Terminé', failed: 'Échec', cancelled: 'Annulé' }

export const Badge = ({ status }) => <span className={`badge ${status}`}>{LIBELLES[status] || status}</span>

export const Card = ({ title, children, className = '' }) => (
  <section className={`card ${className}`}>
    {title && <h3>{title}</h3>}
    {children}
  </section>
)

export const Stat = ({ label, value, hint }) => (
  <div className="stat">
    <div className="stat-label">{label}</div>
    <div className="stat-value">{value}</div>
    {hint && <div className="stat-hint">{hint}</div>}
  </div>
)

export const Erreur = ({ message }) => (message ? <div className="alert">{message}</div> : null)

export const RunsTable = ({ runs }) => (
  <table>
    <thead>
      <tr><th>ID</th><th>Type</th><th>Framework</th><th>Variante</th><th>Configuration</th><th>Statut</th><th>F1</th></tr>
    </thead>
    <tbody>
      {runs.map((r) => (
        <tr key={r.id}>
          <td><Link to={`/runs/${r.id}`}>{r.id}</Link></td>
          <td>{r.kind === 'benchmark' ? 'Benchmark' : 'Audit'}</td>
          <td>{r.framework}</td><td>{r.variante}</td><td>{r.config || 'toutes'}</td>
          <td><Badge status={r.status} /></td>
          <td>{r.score ? (JSON.parse(r.score).f1 ?? '') : ''}</td>
        </tr>
      ))}
      {!runs.length && <tr><td colSpan="7" className="muted">Aucune exécution pour l'instant.</td></tr>}
    </tbody>
  </table>
)
