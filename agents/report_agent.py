def generate_report(llm, context, query):

    if not context or context.strip() == "":
        return "Not available in documents"

    prompt = f"""
You are a STRICT DOCUMENT EXTRACTION SYSTEM.

GOAL:
Extract a COMPLETE but ONLY-DOCUMENT-BASED answer.

RULES:
- DO NOT add outside knowledge
- DO NOT invent information
- DO NOT add policies not present
- DO NOT hallucinate
- DO NOT summarize too short
- DO NOT rewrite creatively

OUTPUT RULE:
- Return ALL relevant lines from context
- Keep original meaning
- Preserve bullet points if present
- Combine ONLY relevant sections from context
- Do NOT add explanations

FORMAT:
- Clean structured text
- Use bullets if available in context
- Do not add headings unless present in context

CONTEXT:
{context}

QUESTION:
{query}

FINAL ANSWER:
"""

    response = llm.invoke(prompt).content
    return response.strip()