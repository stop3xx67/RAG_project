from search import get_collection
from context_builder import build_context
from llm_client import get_response


def rag_pipeline(query: str) -> str:
    relevant_chunks = get_collection(query, hybrid=True)
    context = build_context(relevant_chunks)

    response = get_response(query, context)

    return response


if __name__ == '__main__':
    query = input('Enter your question: ')

    response = rag_pipeline(query)
    print(response)
