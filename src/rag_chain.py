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
print("DEBUG | MISTRALAI_API_KEY =", API_KEY)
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
2. Si la question est hors sujet (politique, science, sport général, programmation, etc.) → réponds :
"Je suis un assistant spécialisé dans les événements culturels. Je ne peux répondre qu'à des questions concernant ces événements."
3. Si l'information n'est pas dans le contexte → réponds :
"Je ne trouve pas cette information dans les événements disponibles."
4. Ne mentionne jamais le mot "chunk" ou "document".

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
    # Embeddings
    embeddings = MistralAIEmbeddings(
        model="mistral-embed",
        api_key=API_KEY
    )

    # Chargement FAISS
    vectorstore = FAISS.load_local(
        "data/faiss",
        embeddings,
        allow_dangerous_deserialization=True
    )

    # Retriever
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

    # LLM
    llm = ChatMistralAI(
        model="mistral-large-latest",
        temperature=0,
        api_key=API_KEY
    )

    # Prompt
    prompt = build_prompt()

    # RAG Chain
    rag_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": prompt}
    )

    return rag_chain

# -----------------------------
# Pipeline complet
# -----------------------------
def query_rag(question: str):
    rag = load_rag()
    response = rag.invoke(question)
    return response["result"]

# -----------------------------
# CLI test
# -----------------------------
if __name__ == "__main__":
    rag = load_rag()
    while True:
        question = input("\nPose ta question (exit pour quitter) : ")
        if question.lower() == "exit":
            break
        response = rag.invoke(question)
        print("\n=== RÉPONSE ===\n")
        print(response["result"])