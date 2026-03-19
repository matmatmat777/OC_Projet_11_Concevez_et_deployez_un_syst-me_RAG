import os
import sys
import json

# Ajout du path src pour que les imports fonctionnent
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from rag_chain import query_rag

# -----------------------------
# Test RAG avec fichier d'annotations
# -----------------------------
def test_rag_with_annotations():
    """Vérifie que le RAG répond correctement à des questions annotées."""

    test_file = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "data", "test", "test_questions.json")
    )

    # Vérification fichier
    assert os.path.exists(test_file), f"Le fichier de test n'existe pas : {test_file}"

    # Chargement dataset
    with open(test_file, "r", encoding="utf-8") as f:
        test_questions = json.load(f)

    # Test des questions
    for item in test_questions:
        question = item["question"]
        expected_answer = item.get("expected_answer", "")

        answer = query_rag(question)

        # Vérifications
        assert isinstance(answer, str)
        assert len(answer) > 0
        assert expected_answer.lower() in answer.lower()