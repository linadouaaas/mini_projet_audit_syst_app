// Toutes les communications avec le serveur Python passent par ce fichier.
// Le jeu de données choisi (opnsense ou cisco) est ajouté automatiquement à chaque demande.
let dataset = (typeof localStorage !== 'undefined' && localStorage.getItem('dataset')) || 'opnsense'
export const getDataset = () => dataset
export const setDataset = (d) => {
  dataset = d
  try { localStorage.setItem('dataset', d) } catch { /* stockage indisponible */ }
}

async function call(url, opts = {}) {
  const r = await fetch(url, opts)
  if (!r.ok) {
    let msg = r.statusText
    try { msg = (await r.json()).detail || msg } catch { /* réponse sans JSON */ }
    throw new Error(typeof msg === 'string' ? msg : JSON.stringify(msg))
  }
  return r.json()
}
const get = (url) => call(url + (url.includes('?') ? '&' : '?') + `dataset=${dataset}`)
const post = (url, body = {}) =>
  call(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ dataset, ...body }) })

export const api = {
  status: () => get('/api/status'),
  configs: () => get('/api/configs'),
  config: (nom) => get(`/api/configs/${nom}`),
  addConfig: (body) => post('/api/configs', body),
  runs: () => get('/api/runs'),
  run: (id) => call(`/api/runs/${id}`),
  startRun: (body) => post('/api/runs', body),
  startBenchmark: (body) => post('/api/benchmarks', body),
  cancel: (id) => post(`/api/runs/${id}/cancel`),
  comparison: () => get('/api/comparison'),
  architectures: () => call('/api/architectures'),
  corpus: () => get('/api/corpus'),
  searchRag: (question) => post('/api/rag/search', { question }),
}
