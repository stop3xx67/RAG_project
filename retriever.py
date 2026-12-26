from embeddings import generate_query_embedding
from weaviate.classes.query import MetadataQuery


def retrieve(collection, query: str, top_k: int = 5):
    query_embedding = generate_query_embedding(query)

    response = collection.query.near_vector(
        near_vector=query_embedding,
        limit=top_k,
        return_metadata=MetadataQuery(distance=True)
        )

    return response.objects


def hybrid_retrieve(collection, query: str, top_k: int = 5):
    query_embedding = generate_query_embedding(query)

    response = collection.query.hybrid(
        query=query,
        vector=query_embedding,
        query_properties=["text"],
        alpha=0.5,
        limit=top_k,
        return_metadata=MetadataQuery(score=True)
    )

    return response.objects