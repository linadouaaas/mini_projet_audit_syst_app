"""Compte les types d'échec par framework et variante, à partir de results/mesures.csv."""
import csv
from collections import Counter, defaultdict

import audit_common as c

lignes = list(csv.DictReader((c.RESULTS / "mesures.csv").open(encoding="utf-8")))
total, echecs = Counter(), defaultdict(Counter)
for l in lignes:
    cle = (l["framework"], l["variante"])
    total[cle] += 1
    if l["exception"]:
        echecs[cle]["exception (plantage, délai)"] += 1
    elif int(l["appels_outil"]) == 0:
        echecs[cle]["outil jamais appelé"] += 1
    elif l["bon_argument"] != "True":
        echecs[cle]["outil appelé avec un mauvais fichier"] += 1
    if not l["exception"] and l["json_valide"] != "True":
        echecs[cle]["JSON final absent ou invalide"] += 1
    if not l["exception"] and l["json_valide"] == "True" and float(l["f1"]) < 0.5:
        echecs[cle]["JSON valide mais F1 < 0,5"] += 1
print("| Framework | Variante | Essais | Type d'échec | Nombre | Part |\n|---|---|---|---|---|---|")
for cle in sorted(total):
    fw, var = cle
    if not echecs[cle]:
        print(f"| {fw} | {var} | {total[cle]} | aucun | 0 | 0 % |")
    for type_, n in echecs[cle].most_common():
        print(f"| {fw} | {var} | {total[cle]} | {type_} | {n} | {n / total[cle]:.0%} |")
