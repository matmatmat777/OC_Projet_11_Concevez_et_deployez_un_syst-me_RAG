import os
import sys
import json

# Ajout du path src pour que les imports fonctionnent
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from rag_chain import load_rag
from langchain_community.vectorstores import FAISS

# -----------------------------
# Test de la vectorstore
# -----------------------------
def test_vectorstore():
    print("DEBUG | Chargement de la RAG…")
    rag = load_rag()
    vectorstore = rag.retriever.vectorstore

    # Vérification du nombre d'éléments indexés
    try:
        docs_count = vectorstore.index.ntotal  # FAISS >=1.8.x
        print(f"✅ Vectorstore contient {docs_count} éléments.")
    except AttributeError:
        print("⚠️ Impossible de récupérer le nombre d'éléments. Vérifiez la version de FAISS.")

    print("Test vectorstore terminé.")

# -----------------------------
# Test du RAG avec annotations
# -----------------------------
def test_rag_with_annotations():
    test_file = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "test", "test_questions.json"))

    if not os.path.exists(test_file):
        raise FileNotFoundError(f"Le fichier de test n'existe pas : {test_file}")

    with open(test_file, "r", encoding="utf-8") as f:
        test_questions = json.load(f)

    rag = load_rag()

    for item in test_questions:
        question = item["question"]
        expected_answer = item.get("expected_answer", "")
        response = rag.invoke(question)
        answer = response["result"]
        print(f"\nQuestion : {question}\nRéponse : {answer}\nAttendu : {expected_answer}\n")
        # Optionnel : assert answer == expected_answer ou assert expected_answer in answer

# -----------------------------
# Exécution directe
# -----------------------------
if __name__ == "__main__":
    test_vectorstore()
    test_rag_with_annotations()