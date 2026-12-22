"""Lance toutes les mesures d'un coup (à lancer pendant un créneau réservé).
Usage : python run_all.py [répétitions] [--dataset cisco]"""
import audit_common  # noqa: F401  (lit --dataset et le transmet aux sous-commandes)
import subprocess
import sys

n = sys.argv[1] if len(sys.argv) > 1 else "3"
for fw in ("langgraph", "crewai", "llamaindex"):
    for var in ("single", "multi"):
        subprocess.run([sys.executable, "bench.py", fw, var, n])
subprocess.run([sys.executable, "bench.py", "llamaindex", "rag", n])
subprocess.run([sys.executable, "grille.py"])
