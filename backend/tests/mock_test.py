
from app.services.mock_llm import generate_answer

# Sample user question
question = "What is Artificial Intelligence?"

# Sample retrieved context
context = """
Artificial Intelligence enables machines to perform tasks
that normally require human intelligence.
"""

# Generate a simulated response
answer = generate_answer(question, context)

print(answer)
