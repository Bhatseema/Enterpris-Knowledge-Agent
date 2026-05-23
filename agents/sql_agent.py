def sql_agent(query, db):
    docs = db.similarity_search(query, k=5)

    if not docs:
        return "No relevant data found"

    return "\n".join([doc.page_content for doc in docs])