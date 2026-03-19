import os
from dotenv import load_dotenv

from langchain_mistralai import ChatMistralAI, MistralAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

# -----------------------------
# Chargement variables d'environnement
# -----------------------------
load_dotenv()
API_KEY = os.getenv("MISTRALAI_API_KEY")

# Vérification clé
if not API_KEY:
    raise ValueError("MISTRALAI_API_KEY non défini. Vérifie ton fichier .env !")

# -----------------------------
# Construction du prompt
# -----------------------------
def build_prompt():
    template = """
Tu es un assistant spécialisé dans les événements culturels et publics en Occitanie.

Ton rôle est de répondre uniquement aux questions concernant :
- des événements
- des festivals
- des concerts
- des expositions
- des activités culturelles
- des dates ou lieux d'événements

Règles importantes :

1. Si la question concerne des événements → réponds en utilisant UNIQUEMENT le CONTEXTE fourni.
2. Si la question est hors sujet → réponds :
"Je suis un assistant spécialisé dans les événements culturels. Je ne peux répondre qu'à des questions concernant ces événements."
3. Si l'information n'est pas dans le contexte → réponds :
"Je ne trouve pas cette information dans les événements disponibles."

CONTEXTE :
{context}

QUESTION :
{question}

RÉPONSE :
"""
    return PromptTemplate(template=template, input_variables=["context", "question"])

# -----------------------------
# Chargement du RAG
# -----------------------------
def load_rag():
    embeddings = MistralAIEmbeddings(
        model="mistral-embed",
        api_key=API_KEY
    )

    vectorstore = FAISS.load_local(
        "data/faiss",
        embeddings,
        allow_dangerous_deserialization=True
    )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

    llm = ChatMistralAI(
        model="mistral-large-latest",
        temperature=0,
        api_key=API_KEY
    )

    prompt = build_prompt()

    rag_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": prompt}
    )

    return rag_chain

# -----------------------------
# Initialisation globale (important pour les tests)
# -----------------------------
RAG = load_rag()

# -----------------------------
# Pipeline complet
# -----------------------------
def query_rag(question: str):
    response = RAG.invoke(question)
    return response["result"]

# -----------------------------
# CLI test
# -----------------------------
if __name__ == "__main__":
    while True:
        question = input("\nPose ta question (exit pour quitter) : ")
        if question.lower() == "exit":
            break

        answer = query_rag(question)
        print("\n=== RÉPONSE ===\n")
        print(answer)