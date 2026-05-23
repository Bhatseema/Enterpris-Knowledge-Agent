def validation_agent(llm, answer):
    prompt = f"""
Check this answer for correctness and clarity.

If correct → return same answer
If not → fix it

Answer:
{answer}
"""

    return llm.invoke(prompt).content