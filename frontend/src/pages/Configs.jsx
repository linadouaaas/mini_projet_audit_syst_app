import { useState } from 'react'
import { Link } from 'react-router-dom'
import { api } from '../api'
import { useLoad } from '../hooks'
import { Card, Erreur } from '../components/ui'

function Detail({ nom }) {
  const { data, error } = useLoad(() => api.config(nom), [nom])
  if (error) return <Erreur message={error} />
  if (!data) return <p className="muted">Chargement…</p>
  return (
    <>
      <div className="row">
        <h3>{data.name}</h3>
        <Link className="btn" to={`/run?config=${data.name}`}>Auditer cette configuration</Link>
      </div>
      <pre className="code">
        {data.content.split('\n').map((l, i) => (
          <div key={i}><span className="num">{i + 1}</span>{l.length > 220 ? l.slice(0, 220) + ' …' : l}</div>
        ))}
      </pre>
      <p className="muted">{data.truth ? `Réponse attendue (vérité terrain, jamais montrée au modèle) : ${data.truth.map((e) => e.type).join(', ')}` : 'Pas de vérité terrain pour cette configuration : le score ne pourra pas être calculé.'}</p>
      <h4>Sortie de l'outil <code>decouper_regles</code></h4>
      <table>
        <thead><tr><th>Ligne</th><th>Élément extrait</th></tr></thead>
        <tbody>{data.rules.map((r) => <tr key={r.ligne}><td>{r.ligne}</td><td><code>{r.texte}</code></td></tr>)}</tbody>
      </table>
    </>
  )
}

function Ajout({ onDone }) {
  const [f, setF] = useState({ name: '', content: '', truth: '' })
  const [msg, setMsg] = useState('')
  const envoyer = async () => {
    try {
      const truth = f.truth.trim() ? JSON.parse(f.truth) : null
      await api.addConfig({ name: f.name, content: f.content, truth })
      setMsg('Configuration ajoutée.'); setF({ name: '', content: '', truth: '' }); onDone()
    } catch (e) { setMsg(`Erreur : ${e.message}`) }
  }
  const lireFichier = async (e) => {
    const fichier = e.target.files[0]
    if (fichier) setF({ ...f, content: await fichier.text(), name: f.name || fichier.name.replace(/[^A-Za-z0-9_.-]/g, '_') })
  }
  return (
    <Card title="Ajouter une configuration">
      <input placeholder="nom.xml" value={f.name} onChange={(e) => setF({ ...f, name: e.target.value })} />
      <input type="file" onChange={lireFichier} />
      <textarea rows="6" placeholder="Contenu de la configuration" value={f.content} onChange={(e) => setF({ ...f, content: e.target.value })} />
      <textarea rows="2" placeholder='Vérité terrain (facultatif) : [{"type": "nat_incorrect", "gravite": "high"}]' value={f.truth} onChange={(e) => setF({ ...f, truth: e.target.value })} />
      <button className="btn" onClick={envoyer}>Ajouter</button> <span className="muted">{msg}</span>
      <p className="muted">Le fichier est enregistré comme donnée. Il n'est jamais exécuté.</p>
    </Card>
  )
}

export default function Configs() {
  const [rechargement, setR] = useState(0)
  const [choix, setChoix] = useState(null)
  const { data, error, loading } = useLoad(api.configs, [rechargement])
  const items = data || []
  return (
    <>
      <h1>Configurations pare-feu</h1>
      <Erreur message={error} />
      <div className="split">
        <div>
          <Card title="Fichiers">
            {loading && <p className="muted">Chargement…</p>}
            {items.map((c) => (
              <button key={c.name} className={`item ${choix === c.name ? 'sel' : ''}`} onClick={() => setChoix(c.name)}>
                <strong>{c.name}</strong>
                <span className="muted">{c.regles} règles{c.verite_terrain ? `, ${c.erreurs_attendues} erreurs attendues` : ', sans vérité terrain'}</span>
              </button>
            ))}
          </Card>
          <Ajout onDone={() => setR((x) => x + 1)} />
        </div>
        <Card>{choix ? <Detail nom={choix} /> : <p className="muted">Choisissez une configuration.</p>}</Card>
      </div>
    </>
  )
}
