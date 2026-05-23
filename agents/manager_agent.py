def manager_agent(llm, query):
    prompt = f"""
You are a Manager Agent in an enterprise AI system.

Decide which agent should handle this query:

Options:
1. Research Agent (general knowledge)
2. Retrieval Agent (documents)
3. SQL Agent (structured data like CSV)
4. Report Agent (final summary)

Return ONLY the agent name.

Query: {query}
"""

    return llm.invoke(prompt).content.strip()