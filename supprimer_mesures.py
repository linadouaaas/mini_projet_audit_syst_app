"""Supprime d'un fichier de mesures toutes les lignes d'une combinaison, pour la refaire.
Usage : python supprimer_mesures.py <framework> <variante>
Une copie de sécurité est créée (mesures.csv.bak)."""
import csv
import shutil
import sys

import audit_common as c

fw, var = sys.argv[1], sys.argv[2]
fichier = c.RESULTS / "mesures.csv"
shutil.copy(fichier, fichier.with_suffix(".csv.bak"))
lignes = list(csv.DictReader(fichier.open(encoding="utf-8")))
gardees = [l for l in lignes if not (l["framework"] == fw and l["variante"] == var)]
with fichier.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=lignes[0].keys())
    w.writeheader()
    w.writerows(gardees)
print(f"{len(lignes) - len(gardees)} lignes supprimées pour {fw} {var}")
