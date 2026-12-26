import weaviate
from weaviate.classes.config import Configure, Property, DataType
from weaviate.util import generate_uuid5


def connect_db():
    return weaviate.connect_to_local()


def create_collection(client):
    if not client.collections.exists("KnowledgeChunk"):
        client.collections.create(
            name="KnowledgeChunk",
            vector_config=Configure.Vectors.self_provided(),
            properties=[
                Property(name="document_id", data_type=DataType.INT),
                Property(name="source_name", data_type=DataType.TEXT),
                Property(name="chunk_id", data_type=DataType.INT),
                Property(name="text", data_type=DataType.TEXT)
            ]
        )

    return client.collections.get("KnowledgeChunk")


def insert_chunks(
    collection,
    chunks: list[dict],
    embeddings: list[list[float]]
) -> None:

    for chunk, embedding in zip(chunks, embeddings, strict=True):

        uuid = generate_uuid5(chunk)

        if not collection.data.exists(uuid):
            collection.data.insert(
                properties=chunk,
                vector=embedding,
                uuid=uuid
            )


if __name__ == '__main__':
    client = connect_db()

    try:
        print(client.is_ready())
    finally:
        client.close()

