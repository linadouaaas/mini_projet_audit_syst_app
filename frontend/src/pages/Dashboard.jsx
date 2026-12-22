import { api } from '../api'
import { useLoad, fmtDuree } from '../hooks'
import { Card, Erreur, RunsTable, Stat } from '../components/ui'

export default function Dashboard() {
  const { data: st, error } = useLoad(api.status, [], 5000)
  const { data: runs } = useLoad(api.runs, [], 4000)
  return (
    <>
      <h1>Firewall AI Auditor</h1>
      <p className="muted">Analyse de sécurité de configurations de pare-feu par agents LLM locaux.</p>
      <Erreur message={error && `Le serveur Python ne répond pas : ${error}. Lancez-le avec : python -m uvicorn backend.main:app --port 8000`} />
      {st && (
        <>
          <div className="grid4">
            <Stat label="Ollama" value={st.ollama ? 'Connecté' : 'Éteint'} hint={st.ollama ? `Modèle ${st.modele} ${st.modele_present ? 'prêt' : 'ABSENT : ollama create audit-model -f Modelfile'}` : 'Lancez : ollama serve'} />
            <Stat label="Configurations" value={st.configs} hint="fichiers dans configs/" />
            <Stat label="Exécutions" value={st.executions} hint={`${st.reussies} réussies, ${st.echecs} échecs`} />
            <Stat label="Durée médiane" value={st.duree_mediane ? fmtDuree(st.duree_mediane) : '-'} hint="exécutions de démonstration" />
          </div>
          <Card title="Frameworks installés">
            <div className="grid3">
              {Object.entries(st.frameworks).map(([nom, f]) => (
                <div key={nom} className="fw">
                  <strong>{nom}</strong>
                  <span className={`badge ${f.installe ? 'done' : 'failed'}`}>{f.installe ? `v${f.version}` : 'Non installé'}</span>
                </div>
              ))}
            </div>
          </Card>
        </>
      )}
      <Card title="Dernières exécutions">
        <RunsTable runs={(runs || []).slice(0, 6)} />
      </Card>
    </>
  )
}
