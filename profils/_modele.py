"""Modèle commun des profils de pare-feu (pfsense, fortigate…) : seuls la politique, l'exemple de JSON
et les remarques de lecture changent d'un produit à l'autre."""

TYPES = """- regle_trop_permissive : une règle autorise plus de trafic que la politique (source, destination ou service trop larges)
- isolation_dmz : le trafic DMZ vers LAN n'est pas bloqué
- nat_incorrect : une redirection de port (NAT ou VIP) ne correspond pas à la politique
- administration_exposee : l'administration du pare-feu est accessible depuis ailleurs que le LAN
- compte_admin_faible : compte administrateur sans mot de passe, ou avec un mot de passe par défaut ou courant
- journalisation_absente : la journalisation exigée par la politique manque
- ordre_regles_incorrect : l'ordre des règles fait qu'une règle en masque une autre et change le résultat voulu par la politique
- parametre_systeme : autre réglage système dangereux (protocole, service, option)"""

BP_PAR_TYPE = {"regle_trop_permissive": "BP-01", "isolation_dmz": "BP-02", "nat_incorrect": "BP-03",
               "administration_exposee": "BP-04", "compte_admin_faible": "BP-05",
               "journalisation_absente": "BP-06", "parametre_systeme": "BP-07", "ordre_regles_incorrect": "BP-08"}


def fabriquer(produit, version, politique, element_exemple, menu_exemple, au_plus_une):
    nombre = ("au plus UNE erreur par rapport à la politique (aucune si elle la respecte)" if au_plus_une
              else "exactement UNE erreur par rapport à la politique")
    final = ("Le bloc JSON final contient au plus UNE erreur : la plus sûre (liste vide si rien ne viole la politique)."
             if au_plus_une else "Le bloc JSON final contient UNE seule erreur : la plus sûre.")
    regles = (
    "Regles de decision : une regle desactivee n'a aucun effet, ne la signale pas. "
    "Une valeur absente (ABSENT, non ou equivalent) doit etre interpretee selon "
    "les indications du profil. "
    "Ne signale une erreur que si un element concret extrait de la configuration "
    "prouve une contradiction avec une exigence explicite de la politique. "
    "N'invente aucune exigence, aucun seuil, aucune restriction et aucune "
    "bonne pratique qui ne figurent pas dans la politique. "
    "Ne transforme pas une recommandation generale en erreur. "
    "Ne deduis pas une erreur a partir d'une simple supposition. "
    "Si la politique ou les informations extraites ne permettent pas de prouver "
    "une violation, ne signale pas cette erreur. "
    "Respecte strictement les exceptions et les elements declares comme NON MISTAKES. "
    "Un exemple de JSON indique uniquement le format, jamais le type d'erreur "
    "a rechercher. "
    + final)
    fmt = (
    '```json\n'
    '{"erreurs": [{"type": "<type_dans_la_liste>", '
    '"element": "<element_reel>", '
    '"menu": "<menu_reel>", '
    '"gravite": "medium"}]}\n'
    '```')
    consigne = ("Pour chaque erreur : où elle se trouve (menu de l'interface et élément de la configuration), "
                "le risque, la gravité (low, medium, high ou critical) et la correction.")
    system = f"""Tu es un auditeur de pare-feu {produit}. Appelle d'abord l'outil decouper_regles avec le nom du fichier :
il renvoie les éléments utiles de la configuration. Compare-les à la politique ci-dessous.
Cette configuration contient {nombre}. N'invente aucun élément.
{regles}
{politique}
Types d'erreur possibles :
{TYPES}
Rédige un court rapport. {consigne}
Termine par un bloc JSON de ce format :
{fmt}"""
    collecte = ("Tu es l'agent de collecte. Appelle l'outil decouper_regles avec le nom du fichier,\n"
                "puis recopie les éléments numérotés tels quels. Ne fais aucune analyse.")
    analyse = f"""Tu es l'agent d'analyse. Compare les éléments de configuration reçus à la politique.
Cette configuration contient {nombre}. N'invente aucun élément.
{regles}
{politique}
Types d'erreur possibles :
{TYPES}
Donne l'erreur trouvée : type, élément concerné, règle de la politique violée, courte raison."""
    rapport = f"""Tu es l'agent de rapport. À partir de l'analyse reçue, rédige un court rapport. {consigne}
Termine par un bloc JSON de ce format :
{fmt}"""
   
    rag_fmt = (
    '```json\n'
    '{"erreurs": [{"type": "<type_dans_la_liste>", '
    '"element": "<element_reel>", '
    '"menu": "<menu_reel>", '
    '"gravite": "medium", '
    '"bp": "<BP-xx>"}]}\n'
    '```'
)
    rag = f"""Tu es un auditeur de pare-feu {produit}. Appelle d'abord l'outil decouper_regles avec le nom du fichier.
Compare les éléments à la politique ci-dessous. Cette configuration contient {nombre}. N'invente rien.
{regles}
{politique}
Types d'erreur possibles :
{TYPES}
Pour l'erreur trouvée, appelle l'outil chercher_bonne_pratique et cite l'identifiant (BP-xx).
Rédige un court rapport. {consigne}
Termine par un bloc JSON de ce format :
{rag_fmt}"""
    return dict(PROMPT_VERSION=version, TYPES=TYPES, SYSTEM=system, COLLECTE=collecte, ANALYSE=analyse,
                RAPPORT=rapport, SYSTEM_RAG=rag, BP_PAR_TYPE=BP_PAR_TYPE)
