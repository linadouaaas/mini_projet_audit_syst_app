# Historique des problèmes rencontrés, solutions et fichiers modifiés

Ce document est une matière première pour le chapitre « Limites et difficultés » du rapport. Chaque ligne : le problème, sa cause, la solution et **où le code a changé**. Statut : ✅ corrigé, 📝 documenté comme limite ou résultat, ⚠️ à surveiller.

## A. Équité entre les trois frameworks
| # | Problème | Cause | Solution | Fichiers modifiés | Statut |
|---|---|---|---|---|---|
| A1 | Le contexte du modèle n'était pas le même partout | CrewAI parle à Ollama par l'API `/v1`, qui ne transmet pas `num_ctx` | Contexte fixé dans le modèle lui-même (`Modelfile`) et déclaré aussi côté CrewAI | `Modelfile`, `agent_crewai.py`, `multi_crewai.py` | ✅ |
| A2 | LlamaIndex coupait ou ralentissait | Délai par défaut de 30 s, et taille de contexte lue sur le modèle (plus grande que 8192) | `request_timeout` et `context_window` fixés explicitement | `agent_llamaindex.py`, `multi_llamaindex.py`, `rag_llamaindex.py` | ✅ |
| A3 | Les modèles « réfléchissent » ou non selon le framework | Option de réflexion différente dans chaque bibliothèque | Désactivée partout (`reasoning=False`, `reasoning_effort="none"`, `thinking=False`) | les 3 fichiers `agent_*.py` et `multi_*.py` | ✅ |
| A4 | La première mesure était trop longue | Chargement du modèle en mémoire compté dans le temps | Préchauffage avant de chronométrer | `bench.py` (`prechauffer`), `run_one.py` | ✅ |
| A5 | Le premier essai RAG était anormalement long | L'index du corpus était construit pendant l'essai chronométré | Index construit avant le chronomètre | `bench.py`, `rag_llamaindex.py` (`_get_retriever`) | ✅ |
| A6 | Les frameworks ne reçoivent pas exactement les mêmes prompts ni ne transmettent l'information pareil | CrewAI ajoute son propre texte ; LlamaIndex partage l'historique ; LangGraph et CrewAI passent la réponse finale | Pas de code : à écrire comme limite de comparaison | `DONNEES_OPNSENSE.md`, `semaine2/03_comprendre_crewai.md` | 📝 |
| A7 | Le suivi en direct du site pouvait fausser les mesures et le comptage des lignes | Événements ajoutés au code des agents | Événements actifs seulement si `AUDIT_EVENTS` est défini (le benchmark ne le définit pas) ; le comptage de lignes ignore les lignes de suivi | `audit_common.py` (`suivi`, `fin_de`, `suivre`), `grille.py` (`loc`) | ✅ |

## B. Données et format des configurations
| # | Problème | Cause | Solution | Fichiers modifiés | Statut |
|---|---|---|---|---|---|
| B1 | Les fichiers OPNsense ne tenaient pas dans le modèle et n'étaient pas des listes de règles | `config.xml` de ~1300 lignes (≈ 12 000 jetons) pour un contexte de 8192 | Extraction ciblée (système, comptes, interfaces, NAT, règles, alias, journalisation) : ≈ 1350 jetons | `opnsense.py` (nouveau), `audit_common.py` (`lire_regles`), `requirements.txt` (`lxml`) | ✅ |
| B2 | Un LLM ne sait pas vérifier un mot de passe haché, et les secrets ne doivent pas lui être transmis | Hachage bcrypt illisible pour un modèle ; règle du sujet | L'outil teste le hachage contre 13 mots de passe courants et ne renvoie que « trouvé : oui/non » ; aucun hachage ni clé n'est transmis | `opnsense.py`, `requirements.txt` (`bcrypt`) | ✅ |
| B3 | La vérité terrain par numéro de ligne n'a pas de sens pour du XML (une seule erreur par fichier, parfois un réglage absent) | Format de réponse du jeu OPNsense | Score par **type d'erreur** pour OPNsense ; (ligne, type) conservé pour Cisco | `bench.py` (`evaluer`), `backend/jobs.py` | ✅ |
| B4 | « F1 : n/a, pas de vérité terrain » | Le fichier de réponses attendues n'existait pas encore | Réponses reçues des auteurs, importées en 5 fichiers `truth/` ; `bench.py` ignore une configuration sans réponse | `importer_verite.py` (nouveau), `docs/reponses_auteurs.json`, `truth/*.json`, `bench.py` | ✅ |
| B5 | Fichier Cisco audité avec les prompts OPNsense : F1 = 0, JSON absent | Un seul jeu de prompts pour deux formats de données | Deux jeux de données séparés (fichiers, réponses, fiches RAG, prompts, résultats) ; option `--dataset` et menu du site | `profils/` (nouveau), `datasets/cisco/` (nouveau), `audit_common.py`, `bench.py`, `rag_llamaindex.py`, `backend/main.py`, `backend/jobs.py`, `frontend/src/api.js`, `frontend/src/App.jsx` | ✅ |
| B6 | Risque de mélanger d'anciennes mesures (Cisco) et les nouvelles | Colonnes et jeu de données différents | Ancien fichier de mesures mis à jour automatiquement ; arrêt avec message si des mesures Cisco sont dans `results/` | `bench.py` (`preparer_csv`), `JEUX_DE_DONNEES.md` | ✅ |
| B7 | Le site plantait avec une ancienne base SQLite | Colonne `dataset` absente | Migration automatique au démarrage | `backend/db.py` | ✅ |

## C. Qualité des réponses du modèle
| # | Problème | Cause | Solution | Fichiers modifiés | Statut |
|---|---|---|---|---|---|
| C1 | Le modèle annonçait 5 ou 6 « erreurs », signalait des règles désactivées, se contredisait | Petit modèle, consigne trop ouverte | Règles de décision ajoutées (prompts `opnsense-v2`) ; nouvelle mesure `nb_annoncees` (nombre d'erreurs du JSON) | `profils/opnsense.py`, `bench.py`, `backend/jobs.py` | ✅ (limite du modèle : 📝) |
| C2 | Le modèle ne pouvait pas nommer la bonne erreur de `config_B` | Le type `ordre_regles_incorrect` n'existait pas dans ma liste | Type ajouté (demande des auteurs), fiche RAG `BP-08` | `profils/opnsense.py`, `corpus/BP-08.md`, `corpus/BP-09.md` | ✅ |
| C3 | L'information de `config_D` n'arrivait jamais au modèle | Section `<syslog>` oubliée par l'extraction (le sujet liste pourtant « logging settings ») | Section ajoutée à l'extraction | `opnsense.py` | ✅ |
| C4 | Risque de « tricher » en ajustant les prompts sur les 5 fichiers mesurés | Mêmes fichiers pour régler et pour mesurer | Règle : ajuster sur le pilote Cisco, **figer**, mesurer OPNsense ; version du prompt dans chaque ligne de mesure ; après les réponses, seules les corrections de couverture (C2, C3) ont été faites | `bench.py` (`prompt_version`), `profils/*.py`, `JEUX_DE_DONNEES.md`, `DONNEES_OPNSENSE.md` | ✅ |
| C5 | Un essai donne des résultats trompeurs (`config_A` agent unique : faux, puis juste après un petit changement de prompt) | Sensibilité du petit modèle ; 1 seul essai | 3 répétitions × 5 configurations ; la variabilité est un résultat | `PLAN_DE_MESURES.md` | 📝 |
| C6 | Le multi-agents est très lent (≈ 4 min 30 de collecte sur 6 min 47) | L'agent de collecte recopie toute la configuration extraite | Non corrigé volontairement (c'est la conception demandée) : mesurer et rapporter | — | 📝 |
| C7 | Cisco : la règle masquée (ligne 6) n'est jamais trouvée, par aucun framework, ni en agent unique ni en multi-agents | Détecter qu'une règle est masquée demande de raisonner sur l'ordre des règles ; même difficulté que `ordre_regles_incorrect` sur OPNsense | Pas de bug. Résultat à rapporter ; piste d'amélioration à tester sur le **pilote** uniquement (voir plus bas) | — | 📝 |

## D. Mesure et score
| # | Problème | Cause | Solution | Fichiers modifiés | Statut |
|---|---|---|---|---|---|
| D1 | « Bonne section XML » toujours à 0, même quand le type était juste | La réponse des auteurs est un long chemin XPath, comparé comme texte au chemin court écrit par le modèle | Comparaison par **section** (`firewall/filter`, `webgui`, `nat`, `syslog`, `system/user`) | `bench.py` (`evaluer`), `importer_verite.py` | ✅ |
| D2 | Échecs d'appel d'outil à compter | Petit modèle | Colonnes `appels_outil`, `bon_argument`, `exception` ; script de classement des échecs | `bench.py`, `analyse_echecs.py` | ✅ |
| D3 | Série interrompue : doublons dans le CSV | Relance sans nettoyage | Suppression d'une combinaison avant de la refaire | `supprimer_mesures.py` | ✅ |

## E. Site web
| # | Problème | Cause | Solution | Fichiers modifiés | Statut |
|---|---|---|---|---|---|
| E1 | Deux exécutions simultanées fausseraient les durées | Un seul processeur pour le modèle | File d'attente : une exécution à la fois | `backend/jobs.py` | ✅ |
| E2 | Risque de perdre des événements de fin de série | Ordre de lecture du statut et des événements | Statut lu avant les événements | `backend/main.py` (`evenements`) | ✅ |
| E3 | Exécutions « en cours » après un arrêt du serveur | Processus interrompu | Marquées « échec : interrompu » au redémarrage | `backend/db.py` | ✅ |
| E4 | Sécurité des fichiers envoyés et du site | Noms de fichiers non fiables, chemins relatifs | Nom contrôlé (expression régulière), fichier jamais exécuté, accès hors dossier refusé | `backend/main.py` | ✅ |
| E5 | Jeu de données inconnu → erreur 500 | Paramètre non validé | Erreur 422 claire | `backend/main.py` | ✅ |
| E6 | Ligne « collecte : début » affichée deux fois | Signalée par le lanceur et par le framework | Doublon masqué dans l'affichage | `frontend/src/pages/RunDetail.jsx` | ✅ |
| E7 | On ne voyait pas quelle version des prompts avait servi | Information absente de l'affichage | Jeu de données et version des prompts dans l'étape « Démarrage » | `run_one.py`, `frontend/src/pages/RunDetail.jsx` | ✅ |
| E8 | Confusion entre audits de démonstration et mesures officielles | Deux chemins d'exécution | Les audits du site vont dans SQLite, les benchmarks dans `results/mesures.csv` (seuls utilisés pour la grille) | `README_WEB.md`, `PLAN_DE_MESURES.md` | 📝 |

## F. Documentation
| # | Problème | Solution | Fichiers |
|---|---|---|---|
| F1 | Les guides parlaient encore de Cisco après le passage à OPNsense | Textes mis à jour, nouveaux guides | `semaine1/07_jeu_de_configurations.md`, `semaine1/livrables/message_binome.txt`, `DONNEES_OPNSENSE.md`, `JEUX_DE_DONNEES.md`, `LISEZMOI.md`, `README.md` |
| F2 | Questions fréquentes (entraînement du modèle, F1 n/a, erreurs multiples) | Section de réponses | `JEUX_DE_DONNEES.md` |

## Où en sont vos derniers essais (22/12)
| Essai | Résultat | Lecture |
|---|---|---|
| Cisco, LangGraph agent unique, `config01` | F1 0,86 (3 trouvées sur 4, précision 1) | Manque seulement `regle_masquee` |
| Cisco, CrewAI agent unique, `config02` | F1 0,86 | Même type manquant |
| Cisco, LangGraph multi-agents, `config01` | F1 0,86 | Même type manquant (le multi-agents n'améliore pas) |
| OPNsense, LangGraph agent unique, `config_A` | F1 1, section et gravité justes | Juste (avant `opnsense-v3` : faux) |
| OPNsense, CrewAI agent unique, `config_A` | F1 1, section et gravité justes | Juste |
Ce sont des **anecdotes** (1 essai chacune) : elles servent à valider le fonctionnement, pas à comparer. La comparaison vient du benchmark (`PLAN_DE_MESURES.md`).

## Problèmes encore ouverts
1. **Ordre des règles** (Cisco `regle_masquee`, OPNsense `ordre_regles_incorrect`) : le petit modèle semble le manquer. À confirmer avec les 3 répétitions ; à discuter dans le rapport (limite du modèle, pas d'un framework).
2. **Lenteur du multi-agents** : coût de la recopie.
3. **Piste d'amélioration à tester uniquement sur le pilote Cisco** : définir plus précisément le type masqué dans `profils/cisco.py` (par exemple « toute règle située après `permit ip any any` est masquée »), passer en `cisco-v2`, refaire **toutes** les mesures Cisco pour les 3 frameworks, et comparer avec `cisco-v1`. Si cela aide, vous pourrez le dire dans le rapport, mais n'ajoutez pas une telle phrase aux prompts OPNsense après avoir vu leurs réponses.
4. **Changement de version du modèle ou d'Ollama** en cours de route : à éviter ; sinon tout refaire.
