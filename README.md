# POC RAG - Assistant de Recommandation d'Événements Culturels

## Description

Ce projet est un Proof of Concept (POC) d'un assistant intelligent capable de fournir des recommandations d'événements culturels en Occitanie, basé sur une approche RAG (Retrieval-Augmented Generation).  
Il utilise les technologies suivantes :  

- **LangChain** pour orchestrer les chaînes de récupération et génération de réponses  
- **FAISS** pour la base vectorielle des événements  
- **MistralAI** pour les embeddings et génération de texte  
- **Open Agenda API** pour récupérer les événements  

---

## Installation

### 1. Cloner le repository :
```
git clone <URL_DU_REPO>
cd rag_events_project
```
### Créer un environnement virtuel et l'activer :
```
python -m venv rag_env
.\rag_env\Scripts\activate
```
### Installer les dépendances :
```
pip install -r requirements.txt
```
### Configurer les variables d'environnement dans un fichier .env :
```
OPENAGENDA_API_KEY=<VOTRE_OPENAGENDA_API_KEY>
MISTRALAI_API_KEY=<VOTRE_MISTRALAI_API_KEY>
```
## Structure du projet

rag_events_project/  
│
├─ src/  
│   ├─ create_ingestion.py      # Récupération et nettoyage des événements  
│   ├─ build_vectorstore.py     # Création et sauvegarde du FAISS index  
│   ├─ rag_chain.py             # Script principal du chatbot  
│  
├─ data/  
│   ├─ raw/                     # Données brutes    
│   ├─ clean/                   # Données nettoyées    
│   ├─ faiss/                   # Base FAISS sauvegardée  
│   └─ test/test_questions.json # Jeu de tests annoté  
│  
├─ tests/  
│   ├─ test_vectorstore.py  
│   ├─ test_ingestion.py   
│   └─ test_rag_with_annotations.py  
│  
├─ .env                        # Clés API  
├─ README.md  
└─ requirements.txt  

## Utilisation

Créer la vectorstore :
```
python src/build_vectorstore.py
```
Lancer le chatbot :
```
python src/rag_chain.py
```
Poser vos questions :

Exemples :

"Événement à Carcassonne ce week-end ?"

"Y a-t-il un festival de musique en Occitanie ce mois-ci ?"

Pour quitter : exit

## Tests

Tester la vectorstore
Tester le RAG avec jeu de questions annoté
Tester l'ingestion
```
pytest -v
```


## Note

Les réponses du chatbot sont limitées aux événements culturels fournis par Open Agenda.

Les questions hors sujet renvoient toujours :
"Je suis un assistant spécialisé dans les événements culturels. Je ne peux répondre qu'à des questions concernant ces événements."

### Auteur

Mathieu DELMAS - Freelance Data Engineer