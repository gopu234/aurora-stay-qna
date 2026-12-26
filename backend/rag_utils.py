
from langchain_openai import ChatOpenAI
import os

# Retrieve the top-k relevant chunks from the vector store
def retrieve(query: str, k: int = 2,vectorstore=None) -> list[str]:
    results = vectorstore.similarity_search(query, k=k)

    # Return each chunk with its content and metadata
    return [
        f"Content:\n{r.page_content}\n\nMetadata:\n{r.metadata}"
        for r in results
    ]

# Define the generation function that prompts the LLM with retrieved context
def generate(query, retrieved_chunks,model) -> str:

    # Hotel-policy rules validated in the notebook (same as the generate() cell used for evaluation)
    rules = """
    1. Use only information explicitly stated in the retrieved policy information.
    2. Do not use outside knowledge or make assumptions. Never invent fees, times, deadlines, limits, or policies.
    3. Answer the specific question directly in the first sentence.
    4. Include every condition, exception, limit, deadline, or fee cap that affects the answer.
    5. If the question names a property, use only the details for that property. Never apply one property's fees or rules to another.
    6. If the answer varies by property, room type, or rate plan and the question does not specify which, say so and give the options found in the retrieved information.
    7. Quote amounts, times, units, and tax notes (for example, "per night", "per stay", "excluding tax") exactly as written.
    8. Leave out retrieved information that is unrelated to the question, and do not repeat duplicate information.
    9. If the retrieved information conflicts, state the conflict instead of choosing one version.
    10. If only part of the question can be answered, answer that part and state what is missing. If none of it can be answered, reply only: "The available policy documents do not contain enough information to answer this question."
    11. Keep the answer concise, clear, and professional for hotel staff to use.
    12. Do not include raw chunk metadata, file paths, or speculative advice in the final answer.
    """

    prompt = f"""
    You are an AI assistant answering questions about hotel policies.

    User Query:
    {query}

    Retrieved Policy Information:
    {retrieved_chunks}

    Rules:
    {rules}

    Answer:
    """

    return model.invoke(prompt)

# Define the full RAG pipeline combining retrieval and generation
def rag(
    query: str,
    k: int = 2,
    model_name: str = "gpt-4o-mini",
    temperature: float = 0.0,
    top_p: float = 1.0,
    max_tokens: int = 512,
    vectorstore=None
):
    # Create the generator model
    model = ChatOpenAI(
        model=model_name,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
        openai_api_key=os.getenv('OPENAI_API_KEY'),
        openai_api_base=os.getenv('OPENAI_API_BASE')
    )

    # Retrieve relevant chunks
    retrieved_chunks = retrieve(query=query, k=k,vectorstore=vectorstore)

    # Generate answer using retrieved chunks
    answer = generate(
        query=query,
        retrieved_chunks=retrieved_chunks,
        model=model
    )

    return answer.content, retrieved_chunks
