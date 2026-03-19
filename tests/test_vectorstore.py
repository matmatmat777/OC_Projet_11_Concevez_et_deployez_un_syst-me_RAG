import os
import sys

# Ajout du path src pour que les imports fonctionnent
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from rag_chain import load_rag

# -----------------------------
# Test de la vectorstore
# -----------------------------
def test_vectorstore_not_empty():
    """Vérifie que la base vectorielle contient bien des documents."""

    rag = load_rag()
    vectorstore = rag.retriever.vectorstore

    docs_count = vectorstore.index.ntotal

    assert docs_count > 0