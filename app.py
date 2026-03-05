from src.rag_pipeline import ask_question

print("\nSwiggy Annual Report RAG QA System\n")

while True:

    query = input("Ask a question (type exit to quit): ")

    if query.lower() == "exit":
        break

    answer, docs = ask_question(query)

    print("\nAnswer:\n", answer)

    print("\nSources:")

    for doc in docs:
        print("Page:", doc.metadata.get("page"))

    print("\n---------------------------\n")