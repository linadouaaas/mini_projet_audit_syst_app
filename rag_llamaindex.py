import asyncio

from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama

import audit_common as c
from audit_common import *

EMBED_MODEL = "nomic-embed-text"
_retrievers = {}


def _get_retriever(dataset=None):
    dataset = dataset or c.DATASET
    if dataset not in _retrievers:  # l'index est construit une fois par jeu de données
        Settings.embed_model = OllamaEmbedding(model_name=EMBED_MODEL, base_url=BASE_URL)
        docs = SimpleDirectoryReader(str(c.chemins(dataset)["corpus"])).load_data()
        _retrievers[dataset] = VectorStoreIndex.from_documents(docs).as_retriever(similarity_top_k=2)
    return _retrievers[dataset]


def chercher(question_audit, dataset=None):
    """Recherche sans passer par l'agent (page « Base RAG » du site)."""
    return [n.get_content() for n in _get_retriever(dataset).retrieve(question_audit)]



def chercher_bonne_pratique(question_audit: str) -> str:
    """Recherche les fiches de bonnes pratiques pertinentes."""

    RAG_CALLS.append(question_audit)

    emit(
        "tool_call",
        tool="chercher_bonne_pratique",
        args={"question_audit": question_audit}
    )

    resultats = _get_retriever().retrieve(question_audit)

    if not resultats:
        return "Aucune fiche de bonne pratique trouvée."

    fiches = []

    for resultat in resultats:
        node = resultat.node
        contenu = node.get_content()

        # Identifier la fiche à partir du nom du fichier
        nom_fichier = node.metadata.get("file_name", "Fiche inconnue")
        identifiant = Path(nom_fichier).stem

        score = resultat.score

        fiches.append(
            f"IDENTIFIANT : {identifiant}\n"
            f"SCORE : {score}\n"
            f"CONTENU :\n{contenu}"
        )

    reponse = "\n\n--------------------\n\n".join(fiches)

    emit(
        "tool_result",
        tool="chercher_bonne_pratique",
        ok=True,
        summary=f"{len(fiches)} fiches",
        docs=fiches
    )

    return reponse


async def _run(nom_fichier: str) -> str:
    _get_retriever()
    llm = Ollama(model=MODEL, base_url=BASE_URL, temperature=0, context_window=NUM_CTX,
                 request_timeout=TIMEOUT, thinking=False, additional_kwargs={"seed": 42})
    agent = FunctionAgent(tools=[decouper_regles, chercher_bonne_pratique], llm=llm,
                          system_prompt=SYSTEM_RAG)
    return str(await agent.run(question(nom_fichier), max_iterations=12))


def run(nom_fichier: str) -> str:
    return asyncio.run(_run(nom_fichier))
