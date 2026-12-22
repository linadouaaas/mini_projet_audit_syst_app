import { useState } from 'react'
import { api } from '../api'
import { useLoad } from '../hooks'
import { Card, Erreur } from '../components/ui'

export default function Knowledge() {
  const { data, error } = useLoad(api.corpus, [])
  const [q, setQ] = useState('telnet autorisé')
  const [res, setRes] = useState(null)
  const [err, setErr] = useState('')
  const [attente, setAttente] = useState(false)
  const chercher = async () => {
    setErr(''); setAttente(true); setRes(null)
    try { setRes((await api.searchRag(q)).fiches) } catch (e) { setErr(e.message) }
    setAttente(false)
  }
  return (
    <>
      <h1>Base de connaissances (RAG)</h1>
      <p className="muted">Fiches de bonnes pratiques du dossier <code>corpus/</code>. L'agent RAG les retrouve par similarité (modèle d'embedding nomic-embed-text).</p>
      <Erreur message={error} />
      <Card title="Tester la recherche">
        <div className="row">
          <input value={q} onChange={(e) => setQ(e.target.value)} style={{ flex: 1 }} />
          <button className="btn primary" onClick={chercher} disabled={attente}>{attente ? 'Recherche…' : 'Chercher'}</button>
        </div>
        <Erreur message={err} />
        {res && <div>{res.map((f, i) => <pre key={i} className="report">{f}</pre>)}</div>}
        <p className="muted">Ce que renvoie la recherche est exactement ce que l'agent reçoit comme contexte. Une question sans rapport renvoie quand même 2 fiches.</p>
      </Card>
      <div className="grid2">
        {(data || []).map((d) => <Card key={d.id}><pre className="report">{d.text}</pre></Card>)}
      </div>
    </>
  )
}
