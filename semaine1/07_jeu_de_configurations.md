# Étape 7 : les configurations du binôme pare-feux (OPNsense)

**Ce que vous faites :** vous rangez les 5 sauvegardes OPNsense reçues et vous demandez les réponses attendues. **Pourquoi :** sans « bonne réponse », impossible de mesurer la justesse. Lisez aussi `DONNEES_OPNSENSE.md` à la racine : il explique comment l'agent lit ces fichiers.

## 7.1 Ce que vous avez reçu
- `config_A.xml` à `config_E.xml` : cinq sauvegardes (`config.xml`) du même pare-feu OPNsense. **XML est du texte** (ni HTML ni binaire) : on l'ouvre avec VS Code, on ne le convertit pas.
- `policy.txt` : la politique de sécurité de référence (copie dans `docs/policy_opnsense.txt`).
- Règle du sujet : chaque fichier contient exactement **une** erreur par rapport à la politique.
- **Ce qui manque : les réponses.** Elles doivent venir de Ramdani et Megrouz (ils ont fabriqué les erreurs).

## 7.2 Ranger les fichiers
1. Les 5 fichiers sont dans `configs/` (déjà fait dans ce projet).
2. Pour chaque fichier, créer `truth/config_X.json` :
```json
{"erreurs": [{"type": "nat_incorrect", "element": "nat/rule", "gravite": "high"}]}
```
`type` est obligatoire (liste de 8 types dans `profils/opnsense.py`) ; `element` et `gravite` sont facultatifs mais donnent des mesures en plus.
3. **Ne jamais copier ces réponses dans un prompt ni les montrer au modèle** (règle du sujet).

## 7.3 Message à envoyer aux auteurs
Utiliser `livrables/message_binome.txt` (mis à jour) : il demande, pour chaque fichier, le type d'erreur, l'élément XML, la gravité, et leur avis sur la liste des 7 types.

## 7.4 Vérifier ce que lit l'agent
```
python -c "import audit_common as c; [print(r['ligne'], r['texte'][:110]) for r in c.lire_regles('config_A.xml')]"
```
Chaque ligne affichée est un élément utile du fichier (système, comptes, interfaces, NAT, règles, journalisation). Le fichier complet fait environ 1300 lignes : trop long pour un petit modèle, d'où cette extraction (environ 1450 jetons).

## 7.5 Questions à vous poser
- Les 8 types couvrent-ils bien la réponse de chaque fichier ? Sinon, discutez avec les auteurs d'une liste commune.
- L'extraction montre-t-elle tout ce qu'il faut pour trouver chaque erreur ? Une erreur peut être un réglage **absent** et non faux : l'agent doit alors le déduire d'un champ manquant.

**Terminé quand :** `configs/` contient les 5 fichiers, `truth/` contient les 5 réponses reçues des auteurs, et vous avez lu la sortie de la commande 7.4.
