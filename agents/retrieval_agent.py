def retrieve_docs(query, db):
    results = db.similarity_search(query, k=5)

    if not results:
        return "Not available in documents"

    # 🔥 FILTER RELEVANT CHUNKS (IMPORTANT)
    filtered = []

    query_words = query.lower().split()

    for doc in results:
        text = doc.page_content.lower()

        if any(word in text for word in query_words):
            filtered.append(doc)

    # fallback if nothing matched
    if not filtered:
        filtered = results[:2]

    # ⭐ keep only TOP 2 relevant
    top_docs = filtered[:2]

    return "\n\n".join(doc.page_content for doc in top_docs)