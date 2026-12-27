from search import get_collection


good_queries = [
    "How much does the Professional plan cost?",
    "How can I reset my password?",
    "Can I get a refund for my subscription?",
    "How does CloudDesk protect customer data?",
    "What discounts does CloudDesk offer?"
]

bad_queries = [
    "Who won the 2022 FIFA World Cup?",
    "How to cook pasta?",
    "What is the capital of Japan?",
    "Does CloudDesk accept cryptocurrency payments?",
    "Does CloudDesk offer lifetime subscriptions?"
]


def evaluate_retrieval(queries: list[str]):
    for index, query in enumerate(queries, start=1):
        print(f'\n========== Query {index} ==========')
        print(f'Question: {query}')

        chunks = get_collection(query, hybrid=False)

        print(f'Retrieved chunks: {len(chunks)}')

        if not chunks:
            print('No relevant context found.')
            continue

        for obj in chunks:
            print(f"Source: {obj.properties['source_name']}")
            print(f"Chunk ID: {obj.properties['chunk_id']}")
            print(f"Distance: {obj.metadata.distance:.4f}")
            print(f"Text: {obj.properties['text']}")
            print('-' * 50)


if __name__ == '__main__':
    print('\n========== GOOD QUERIES ==========')
    evaluate_retrieval(good_queries)

    print('\n========== BAD QUERIES ==========')
    evaluate_retrieval(bad_queries)