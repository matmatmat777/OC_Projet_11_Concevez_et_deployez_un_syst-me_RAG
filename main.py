from src.build_vectorstore import build_vectorstore
from src.rag_chain import load_chain

print("Construction du vectorstore...")
build_vectorstore()

qa_chain = load_chain()

while True:

    question = input("\nQuestion : ")

    if question == "exit":
        break

    response = qa_chain.invoke(question)

    print("\nRéponse :")
    print(response["result"])