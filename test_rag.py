
from rag_llamaindex import chercher

tests = [
    {
        "question": "Une règle autorise le service Telnet depuis le réseau LAN vers Internet.",
        "expected": ["BP-01"]
    },
    {
        "question": "Un serveur situé dans la DMZ peut initier des connexions vers les machines du LAN.",
        "expected": ["BP-02"]
    },
    {
        "question": "Une redirection NAT envoie le trafic HTTP vers une mauvaise adresse IP interne.",
        "expected": ["BP-03"]
    },
    {
        "question": "L'interface web d'administration OPNsense est accessible depuis le WAN.",
        "expected": ["BP-04"]
    },
    {
        "question": "Le compte administrateur utilise encore un mot de passe par défaut.",
        "expected": ["BP-05"]
    },
    {
        "question": "Les règles qui bloquent le trafic ne génèrent aucun journal.",
        "expected": ["BP-06"]
    },
    {
        "question": "L'administration du pare-feu utilise HTTP au lieu de HTTPS.",
        "expected": ["BP-07"]
    },
    {
        "question": "Une règle autorisant tout le trafic est placée avant une règle de blocage plus précise.",
        "expected": ["BP-08", "BP-01"]
    },
    {
        "question": "Un service d'administration inutile reste activé sur le pare-feu.",
        "expected": ["BP-07"]
    },
    {
        "question": "La configuration du pare-feu contient des règles inutilisées qui n'ont pas été révisées.",
        "expected": ["BP-09"]
    }
]

correct = 0

print("\n========== RAG RETRIEVAL TESTS ==========\n")

for i, test in enumerate(tests, 1):

    print(f"\nTEST {i}")
    print("Question:", test["question"])

    try:
        documents = chercher(test["question"])

        retrieved = []

        for doc in documents:
            # Extract BP identifier from document title
            for bp in [f"BP-{n:02d}" for n in range(1, 10)]:
                if bp in doc and bp not in retrieved:
                    retrieved.append(bp)

        print("Expected:", test["expected"])
        print("Retrieved:", retrieved)

        if any(bp in retrieved for bp in test["expected"]):
            print("RESULT: PASS")
            correct += 1
        else:
            print("RESULT: FAIL")

        print("-" * 50)

    except Exception as e:
        print("ERROR:", e)

print("\n========== FINAL RESULTS ==========")
print(f"Correct retrievals: {correct}/{len(tests)}")
print(f"Accuracy: {correct / len(tests) * 100:.1f}%")
