# Les deux jeux de données : OPNsense (principal) et Cisco (pilote)

## Pourquoi deux jeux, séparés
Un jeu de données = ses fichiers de configuration, ses réponses attendues, ses fiches RAG, **ses instructions au modèle (prompts)** et ses résultats. Les mélanger donne des résultats faux. Exemple vécu : le fichier Cisco `config01.cfg` audité avec les instructions OPNsense donne un modèle qui invente des types d'erreur qui n'existent pas dans les réponses attendues, ne produit pas le JSON, et un F1 de 0. Le modèle n'est pas en cause : on lui a posé la mauvaise question.

| | OPNsense (principal) | Cisco (pilote) |
|---|---|---|
| Fichiers à auditer | `configs/` (`config_A.xml` … `config_E.xml`) | `datasets/cisco/configs/` (`config01.cfg`, `config02.cfg`) |
| Réponses attendues | `truth/` (à recevoir des auteurs) | `datasets/cisco/truth/` (fournies) |
| Fiches RAG | `corpus/` (8 fiches OPNsense) | `datasets/cisco/corpus/` (8 fiches ACL) |
| Prompts et types | `profils/opnsense.py` (8 types, politique, version `opnsense-v3`) | `profils/cisco.py` (5 types, version `cisco-v1`, identiques au premier kit) |
| Score | type d'erreur (une erreur par fichier) | (ligne, type), comme avant |
| Résultats | `results/` | `results_cisco/` |

## Comment choisir le jeu
- **Ligne de commande** : ajouter `--dataset cisco` (rien = OPNsense).
```
python bench.py langgraph single 3 --dataset cisco
python run_one.py crewai single config01.cfg --dataset cisco
python grille.py --dataset cisco
python run_all.py 3 --dataset cisco
```
- **Site web** : menu « Jeu de données » en haut de la barre de gauche. Il change la liste des configurations, les exécutions, la comparaison et la base RAG.

## Vos anciennes mesures (premier kit)
1. Créez le dossier `results_cisco/` et déplacez-y le contenu de l'ancien `results/` (le fichier `mesures.csv` et les rapports `.md`).
2. Lancez n'importe quelle commande `--dataset cisco` : l'ancien `mesures.csv` est mis à jour automatiquement (colonnes `dataset` et `prompt_version` ajoutées, valeur `ancien` pour les anciennes lignes, copie de sécurité `mesures.csv.bak`).
3. Si vous oubliez l'étape 1 et lancez le jeu OPNsense, `bench.py` s'arrête avec un message : il ne mélange jamais les deux.
4. Vos anciennes mesures restent valables : les prompts et le score du jeu Cisco sont les mêmes qu'avant.

## Que faire des deux jeux dans le rapport
- **OPNsense = expérience principale** : c'est le jeu fourni par le binôme pare-feux, avec une vraie politique. La grille notée et le choix du framework s'appuient dessus.
- **Cisco = expérience pilote** : mise au point du protocole et des prompts, vérification que le code marche, et deuxième point de comparaison (« les frameworks se classent-ils de la même façon sur un autre format ? »). Décrivez-la comme telle.
- Règle de méthode : ajustez les prompts sur le jeu pilote, **figez-les**, puis mesurez le jeu principal. Ajuster les prompts sur les mêmes 5 fichiers que vous mesurez revient à tricher sans le vouloir (le prompt « apprend » les fichiers de test).
- Tout changement de prompt change `prompt_version` : les mesures de versions différentes ne se comparent pas. Refaites alors toutes les mesures du jeu, pour les trois frameworks.

## RAG : ajouter d'autres documents
Oui, c'est possible, jeu par jeu.
1. Déposer des fichiers `.md` ou `.txt` dans le dossier `corpus/` du jeu (`corpus/` pour OPNsense, `datasets/cisco/corpus/` pour Cisco).
2. Un document = un sujet, 3 à 10 lignes, un titre. Les longs documents sont découpés en morceaux : la recherche peut alors renvoyer un morceau sans rapport. Préférez plusieurs petites fiches à un PDF entier (pour un PDF : copiez les paragraphes utiles dans un fichier texte).
3. Nom conseillé : `BP-09.md` pour une fiche de bonne pratique, `REF-01.md` pour un extrait de document officiel (guide du constructeur, ANSSI, CIS). **Citez la source** (titre, auteur, année, lien) dans le fichier.
4. Seules les fiches `BP-01` à `BP-07` (OPNsense) ou `BP-01` à `BP-05` (Cisco) comptent dans la mesure `bp_ok` : elles sont reliées aux types d'erreur par `BP_PAR_TYPE` dans `profils/*.py`. Ajoutez un type ? Ajoutez sa fiche et sa ligne dans `BP_PAR_TYPE`.
5. **Ne jamais mettre dans le corpus la réponse d'un fichier** (« config_C contient telle erreur ») : le RAG serait truqué.
6. L'index est reconstruit à chaque lancement : pas de commande à faire. Mais si vous changez le corpus, refaites **toutes** les mesures RAG du jeu.
7. Vérifier ce que renvoie la recherche : page « Base RAG » du site, ou `python -c "import rag_llamaindex as r; print(r.chercher('telnet', 'cisco'))"`.

## Questions fréquentes

**Est-ce que j'entraîne le modèle ? Est-ce qu'il connaît déjà les erreurs ?**
Non, aucun entraînement. Les poids du modèle ne changent jamais, ni pendant une exécution, ni entre deux exécutions, et le modèle ne garde aucun souvenir d'un audit précédent : chaque audit repart de zéro. Ce que le modèle « sait » vient de trois sources seulement :
1. **Sa culture générale**, acquise avant que vous ne le téléchargiez (il sait ce qu'est telnet, un NAT, une règle « any any »). Un petit modèle en sait moins et se trompe plus.
2. **Ce que vous lui donnez à chaque audit** : les instructions (politique, types d'erreur), le résultat de l'outil (la configuration extraite) et, pour le RAG, les fiches retrouvées.
3. Rien d'autre. Il n'a jamais vu vos fichiers ni les réponses attendues avant l'audit, et vos mesures ne l'améliorent pas.
Votre expérience mesure donc : « un petit modèle généraliste, sans entraînement, encadré par chaque framework, trouve-t-il l'erreur ? ». C'est ce que le sujet demande. Si le modèle connaissait les réponses (dans le prompt, le corpus ou un entraînement), vos résultats ne vaudraient rien : c'est la fuite de données, et c'est exactement ce que la règle du sujet interdit. L'entraînement d'un modèle (fine-tuning) est un autre travail, hors de ce mini-projet ; avec 5 fichiers il apprendrait par cœur.

**Pourquoi « F1 n/a » sur le site ?** Il n'existe pas de fichier `truth/<nom>.json` pour cette configuration : le score ne peut pas être calculé. Ce n'est pas une erreur du modèle. Les réponses doivent venir des auteurs des fichiers.

**Pourquoi le modèle annonce-t-il plusieurs erreurs alors qu'il n'y en a qu'une ?** Les petits modèles ont du mal à se retenir et à rester cohérents. Ce comportement est un résultat à mesurer : la colonne `nb_annoncees` du CSV compte les erreurs du JSON final, et la précision baisse quand le modèle en annonce trop. Notez aussi les cas où le texte du rapport et le JSON final ne disent pas la même chose.
