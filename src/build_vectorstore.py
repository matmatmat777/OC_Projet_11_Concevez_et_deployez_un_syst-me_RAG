import os
import json
from pathlib import Path
from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_mistralai import MistralAIEmbeddings

# -----------------------------
# Charger .env
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
env_path = BASE_DIR / ".env"
load_dotenv(dotenv_path=env_path)

MISTRALAI_API_KEY = os.getenv("MISTRALAI_API_KEY")
print("DEBUG | MISTRALAI_API_KEY =", MISTRALAI_API_KEY)

if not MISTRALAI_API_KEY:
    raise ValueError("❌ MISTRALAI_API_KEY non trouvé. Vérifie ton fichier .env !")

# -----------------------------
# Importer fonctions d'ingestion
# -----------------------------
from create_ingestion import fetch_all_events, clean_events

# -----------------------------
# Chemins fichiers
# -----------------------------
RAW_EVENTS_FILE = BASE_DIR / "data/raw/events_raw.json"
CLEAN_EVENTS_FILE = BASE_DIR / "data/clean/events_clean.json"
FAISS_DIR = BASE_DIR / "data/faiss"

FAISS_DIR.mkdir(parents=True, exist_ok=True)

# -----------------------------
# Charger ou générer données
# -----------------------------
if CLEAN_EVENTS_FILE.exists():
    print("📄 Chargement des événements nettoyés existants...")
    with open(CLEAN_EVENTS_FILE, "r", encoding="utf-8") as f:
        events = json.load(f)
else:
    print("📡 Récupération des événements bruts...")
    raw_events = fetch_all_events()
    events = clean_events(raw_events)

    CLEAN_EVENTS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(CLEAN_EVENTS_FILE, "w", encoding="utf-8") as f:
        json.dump(events, f, ensure_ascii=False, indent=2)

print(f"✅ {len(events)} événements prêts à être transformés en chunks")

# -----------------------------
# Transformer en Documents LangChain
# -----------------------------
documents = [
    Document(
        page_content=ev["text"],
        metadata={
            "uid": ev["uid"],
            "location": ev["location"],
            "start_date": ev["start_date"],
            "end_date": ev["end_date"]
        }
    )
    for ev in events
]

# -----------------------------
# Découpage en chunks
# -----------------------------
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
docs = splitter.split_documents(documents)
print(f"🧩 {len(docs)} chunks générés")

# -----------------------------
# Embeddings Mistral (clé explicite)
# -----------------------------
embeddings = MistralAIEmbeddings(
    model="mistral-embed",
    api_key=MISTRALAI_API_KEY
)

# -----------------------------
# Construire et sauvegarder FAISS
# -----------------------------
vectorstore = FAISS.from_documents(docs, embeddings)
vectorstore.save_local(str(FAISS_DIR))

print(f"💾 FAISS vector store sauvegardé dans {FAISS_DIR}")
print("🎉 FINI !")