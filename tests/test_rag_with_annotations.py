import os
import sys
import json

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from rag_chain import query_rag

# -----------------------------
# Test RAG avec fichier d'annotations
# -----------------------------
def test_rag_with_annotations():
    test_file = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "test", "test_questions.json"))

    if not os.path.exists(test_file):
        raise FileNotFoundError(f"Le fichier de test n'existe pas : {test_file}")

    with open(test_file, "r", encoding="utf-8") as f:
        test_questions = json.load(f)

    for item in test_questions:
        question = item["question"]
        expected_answer = item.get("expected_answer", "")
        answer = query_rag(question)
        print(f"\nQuestion : {question}\nRéponse : {answer}\nAttendu : {expected_answer}\n")
        # Optionnel : assert answer == expected_answer ou assert expected_answer in answer

# -----------------------------
# Exécution directe
# -----------------------------
if __name__ == "__main__":
    test_rag_with_annotations()