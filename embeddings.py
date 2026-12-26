from sentence_transformers import SentenceTransformer


model = SentenceTransformer('all-MiniLM-L6-v2')


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    return model.encode(texts).tolist()


def generate_query_embedding(query: str) -> list[float]:
    return model.encode(query).tolist()

    

