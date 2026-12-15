# Temporary Mock LLM for IntelliDocs

def generate_answer(question, context):
    """
    Simulates an LLM response.
    This is temporary and does not call a real AI model.
    """

    response = f"""
    Mock LLM Response:

    Your question: {question}

    Retrieved context:
    {context}

    Answer:
    Based on the provided context, this is a simulated answer.
    A real LLM will generate a meaningful answer using the context.
    """

    return response
