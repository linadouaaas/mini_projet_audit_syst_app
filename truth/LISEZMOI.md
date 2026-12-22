# Vérité terrain (réponses des auteurs)

Les réponses de Ramdani et Megrouz sont dans `docs/reponses_auteurs.json`. Pour (re)générer les 5 fichiers `truth/config_X.json` :
```
python importer_verite.py docs/reponses_auteurs.json
```
Le script ajoute `sections` (mots-clés du chemin XML : `firewall/filter`, `webgui`, `nat`, `syslog`, `system/user`) pour mesurer « bonne section XML ». Si les auteurs corrigent une réponse, modifiez le JSON source et relancez la commande.

## Format d'un fichier (pour mémoire)

Pour chaque fichier `configs/config_X.xml`, créer `truth/config_X.json` (même nom, extension `.json`) :

```json
{"erreurs": [{"type": "nat_incorrect", "element": "nat/rule", "gravite": "high"}]}
```

- `type` (obligatoire) : l'un des 8 types de `profils/opnsense.py` (`TYPES`). Si leur réponse ne rentre pas exactement dans un type, discutez avec eux d'une liste commune, puis modifiez `TYPES` et `BP_PAR_TYPE` **une seule fois**.
- `element` (facultatif) : un morceau du chemin XML ou de la description de l'élément fautif.
- `gravite` (facultatif) : `low`, `medium`, `high` ou `critical`.

Chaque fichier contient exactement **une** erreur.
(Le jeu pilote Cisco, dans `datasets/cisco/truth/`, utilise aussi un champ `ligne` ; voir `JEUX_DE_DONNEES.md`.)
Ces réponses ne doivent **jamais** être montrées au modèle ni collées dans un prompt (règle du sujet). Elles ne servent qu'à `bench.py` et au site pour calculer les scores.
Sans fichier de vérité terrain, `bench.py` ignore la configuration et le site n'affiche pas de score.
