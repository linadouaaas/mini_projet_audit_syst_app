# Intégrer les configurations OPNsense du binôme pare-feux

## Ce que vous avez reçu
`config_A.xml` à `config_E.xml` (sauvegardes OPNsense) et `policy.txt`. **XML est un fichier texte** : on le garde tel quel dans `configs/`, on l'ouvre avec VS Code. Rien à convertir.

## Pourquoi le code a changé
Le kit de départ lisait des listes d'accès en lignes (style Cisco). Les fichiers OPNsense sont différents :
| Avant | Maintenant |
|---|---|
| Une règle par ligne | Une arborescence XML de ~1300 lignes (45 Ko, environ 12 000 jetons) |
| Le fichier tenait dans le contexte du modèle | Il ne tient pas dans 8192 jetons |
| 5 types d'erreurs d'ACL | 8 types liés à la politique OPNsense |
| Une réponse = (ligne, type) | Une réponse = type, plus élément et gravité (facultatifs) |

> Historique des versions (colonne `prompt_version` du CSV) :
> - `opnsense-v2` : règles de décision ajoutées (ignorer les règles désactivées, ne signaler que ce qui viole clairement la politique, une seule erreur dans le JSON).
> - `opnsense-v3` (actuelle) : (1) nouveau type `ordre_regles_incorrect`, demandé par les auteurs dans leurs réponses ; (2) l'outil transmet maintenant aussi la section `<syslog>` (réglages de journalisation), qui était oubliée alors que le sujet liste « logging settings » parmi les sections à montrer. Aucune autre modification du prompt n'a été faite après avoir connu les réponses.
> Le jeu Cisco garde ses prompts d'origine (`cisco-v1`). Voir `JEUX_DE_DONNEES.md`.

## Ce qui a été fait
1. **`opnsense.py`** : extrait les éléments utiles (système, comptes, interfaces, NAT, règles de pare-feu, alias, journalisation), champs vides omis, règles triées par `sequence`. Résultat : environ 20 lignes, 1450 jetons par fichier.
2. **Les secrets ne sont jamais transmis au modèle** (hachages, clés, certificats). Pour les comptes, l'outil **teste lui-même** le hachage contre 13 mots de passe courants (bcrypt) et écrit seulement « mot_de_passe_courant_trouve = OUI/non » : un LLM ne sait pas vérifier un hachage (le sujet le dit).
3. **`audit_common.py`** : la politique (réseau + règles 1 à 6 + remarques) est dans le prompt ; l'agent sait qu'il y a exactement une erreur ; 7 types ; le rapport doit donner l'emplacement (menu + élément XML), le risque, la gravité et la correction, puis un bloc JSON.
4. **Score** : on compare les **types** (une erreur par fichier). Mesures en plus si les réponses les contiennent : `element_ok`, `gravite_ok`, et `bp_ok` pour la version RAG.
5. **Corpus RAG** : 8 fiches OPNsense (`BP-01` à `BP-08`), une par type d'erreur.
6. Le site web et `bench.py` acceptent les fichiers `.xml`. Une configuration **sans** fichier `truth/` est ignorée par `bench.py` (message clair) et affichée sans score sur le site.
7. Le nom de l'outil reste `decouper_regles` (il découpe maintenant la configuration en éléments).

## Les 8 types (validés avec les auteurs)
| Type | Sens | Fiche RAG |
|---|---|---|
| regle_trop_permissive | une règle autorise plus que les règles 1, 2, 3 ou 6 | BP-01 |
| isolation_dmz | trafic DMZ vers LAN non bloqué (règle 4) | BP-02 |
| nat_incorrect | redirection de port ne correspondant pas à la règle 3 | BP-03 |
| administration_exposee | administration accessible hors du LAN (règle 5) | BP-04 |
| compte_admin_faible | compte administrateur mal protégé | BP-05 |
| journalisation_absente | blocage journalisé du reste manquant (règle 6) | BP-06 |
| ordre_regles_incorrect | ordre des séquences qui annule une règle (ajouté : proposé par les auteurs) | BP-08 |
| parametre_systeme | autre réglage système dangereux | BP-07 |
Ces types sont un classement **général** tiré de la politique : ils ne disent rien sur ce que contient chaque fichier. Si les réponses des auteurs ne rentrent pas dedans, changez `TYPES` et `BP_PAR_TYPE` dans `audit_common.py` une seule fois, et adaptez les fiches de `corpus/`.

## Ce qu'il vous reste à faire
1. Envoyer `semaine1/livrables/message_binome.txt` et recevoir les réponses.
2. Créer `truth/config_A.json` … `config_E.json` (format dans `truth/LISEZMOI.md`).
3. Vérifier la sortie de l'outil : `python -c "import audit_common as c; [print(r['ligne'], r['texte'][:110]) for r in c.lire_regles('config_A.xml')]"`
4. Installer les deux paquets en plus : `pip install -r requirements.txt` (ajoute `lxml` et `bcrypt`).
5. Premier essai sans réponse attendue : `python run_one.py langgraph single config_A.xml`.

## Règles du sujet à respecter (extrait de `policy.txt`)
- Ne pas montrer les réponses attendues au modèle.
- Ne pas envoyer de vrais secrets à un LLM externe : ici le modèle est local (Ollama), et les hachages ne sont de toute façon pas transmis.
- Vérifier soi-même chaque erreur annoncée par le modèle dans le XML (il peut inventer un élément ou mal lire l'ordre des règles).
- Ne pas restaurer ces fichiers dans un pare-feu : ils servent à l'analyse seulement.
- Rédiger les réponses finales du rapport avec vos propres mots.

## Deux points d'attention pour votre rapport
- **Limite de comparaison** : dire au modèle « il y a exactement une erreur » simplifie la tâche. C'est le même énoncé pour les trois frameworks ; mentionnez-le.
- **Le multi-agents** recopie les éléments d'un agent à l'autre : une erreur de recopie peut faire disparaître l'erreur à trouver. C'est un résultat à observer, pas un bug à cacher.
