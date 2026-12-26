from retriever import retrieve, hybrid_retrieve
from vector_store import connect_db


def get_collection(query: str, hybrid: bool = False):
    client = connect_db()

    try:
        collection = client.collections.get("KnowledgeChunk")

        if not hybrid:

            top_embeddings = retrieve(
                collection=collection,
                query=query
                )

        else:
            top_embeddings = hybrid_retrieve(
                collection=collection,
                query=query
                )

    finally:
        client.close()

    return top_embeddings


if __name__ == '__main__':
    queries = [
        "How much does the Professional plan cost?",
        "How can I reset my password?",
        "Can I get a refund for my subscription?",
        "How does CloudDesk protect customer data?",
        "What should I do if CloudDesk is not working?"
    ]

    for index, query in enumerate(queries, start=1):
        print(f'\n========== Query {index} ==========')
        print(f'Question: {query}')

        semantic_results = get_collection(query, hybrid=False)
        hybrid_results = get_collection(query, hybrid=True)

        print('\n========== Semantic Search ==========\n')

        for obj in semantic_results:
            print(f"Source name: {obj.properties['source_name']}")
            print(f"Chunk ID: {obj.properties['chunk_id']}")
            print(f"Distance: {obj.metadata.distance:.4f}")
            print(f"Text: {obj.properties['text']}")
            print('-' * 50)

        print('\n========== Hybrid Search ==========\n')

        for obj in hybrid_results:
            print(f"Source name: {obj.properties['source_name']}")
            print(f"Chunk ID: {obj.properties['chunk_id']}")
            print(f"Score: {obj.metadata.score:.4f}")
            print(f"Text: {obj.properties['text']}")
            print('-' * 50)