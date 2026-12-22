# Étape 5 : l'environnement Python

**Ce que vous faites :** vous créez un espace isolé pour les bibliothèques du projet. **Pourquoi :** les trois frameworks ont des dépendances qui peuvent se contredire avec d'autres programmes de votre ordinateur. Un « environnement virtuel » garde tout dans le dossier du projet. Les versions exactes sont écrites dans `requirements.txt` : c'est ce qui rend l'expérience reproductible.

## 5.1 Créer et activer
Dans le terminal de VS Code, à la racine du projet :
```
python -m venv .venv
```
Activer :
- Linux / Mac : `. .venv/bin/activate`
- Windows (PowerShell) : `.venv\Scripts\Activate.ps1`
- Windows (cmd) : `.venv\Scripts\activate.bat`
Le terminal affiche `(.venv)` au début de la ligne. **À refaire à chaque nouveau terminal.**
Si PowerShell refuse (« l'exécution de scripts est désactivée ») : `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, puis recommencer.

## 5.2 Installer
```
pip install -r requirements.txt
```
Cela installe LangChain/LangGraph, CrewAI, LlamaIndex et les connecteurs Ollama. Comptez plusieurs minutes et plusieurs centaines de Mo.

## 5.3 Dire à VS Code d'utiliser cet environnement
Ctrl+Maj+P > « Python: Select Interpreter » > choisir celui dont le chemin contient `.venv`.

## 5.4 Vérifier
```
pip list
```
On doit y voir `langgraph`, `crewai`, `llama-index-core`, `langchain-ollama`.
Noter les versions dans `journal.md` (copier la sortie de `pip freeze` dans un fichier `versions.txt` et le commiter est encore mieux).

## Si ça ne marche pas
| Symptôme | Solution |
|---|---|
| `pip` : erreur de compilation | Version de Python trop récente : installer Python 3.12 et refaire `.venv` |
| Conflit de versions | Supprimer le dossier `.venv` et recommencer proprement |
| Réseau lent ou bloqué | Essayer depuis un autre réseau, ou demander l'accès au proxy du labo |

**Terminé quand :** `pip list` montre les frameworks et le terminal affiche `(.venv)`.
