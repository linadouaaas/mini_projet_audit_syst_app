"""Jeu de données n°1 (pilote) : listes d'accès de type Cisco, 5 types d'erreurs, vérité terrain par ligne."""
NOM = "cisco"
PROMPT_VERSION = "cisco-v1"

TYPES = """- any_any : permit ip any any
- service_non_securise : telnet (23) ou ftp (21) autorisé
- admin_exposee : SSH (22) ou RDP (3389) autorisé depuis any
- regle_masquee : règle jamais atteinte à cause d'une règle précédente
- doublon : règle identique à une précédente (signaler la seconde)"""

FORMAT_JSON = """```json
{"erreurs": [{"ligne": 3, "type": "any_any"}]}
```"""

SYSTEM = f"""Tu es un auditeur de pare-feu. Appelle d'abord l'outil decouper_regles avec le nom du fichier.
N'invente aucune règle. Cherche uniquement ces erreurs :
{TYPES}
Rédige un court rapport, puis termine par un bloc JSON de ce format :
{FORMAT_JSON}"""

COLLECTE = """Tu es l'agent de collecte. Appelle l'outil decouper_regles avec le nom du fichier,
puis recopie les règles numérotées telles quelles. Ne fais aucune analyse."""

ANALYSE = f"""Tu es l'agent d'analyse. À partir des règles numérotées reçues, trouve les erreurs.
N'invente aucune règle. Cherche uniquement ces erreurs :
{TYPES}
Donne une liste : numéro de ligne, type, courte raison."""

RAPPORT = f"""Tu es l'agent de rapport. À partir de la liste d'erreurs reçue, rédige un court rapport,
puis termine par un bloc JSON de ce format :
{FORMAT_JSON}"""

BP_PAR_TYPE = {"any_any": "BP-01", "service_non_securise": "BP-02", "admin_exposee": "BP-03",
               "regle_masquee": "BP-04", "doublon": "BP-05"}

SYSTEM_RAG = f"""Tu es un auditeur de pare-feu. Appelle d'abord l'outil decouper_regles avec le nom du fichier.
N'invente aucune règle. Cherche uniquement ces erreurs :
{TYPES}
Pour chaque type d'erreur trouvé, appelle l'outil chercher_bonne_pratique et cite l'identifiant (BP-xx).
Rédige un court rapport, puis termine par un bloc JSON de ce format :
```json
{{"erreurs": [{{"ligne": 3, "type": "any_any", "bp": "BP-01"}}]}}
```"""
