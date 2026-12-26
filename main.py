from loader import load_documents
from preprocessing import clean_documents
from chunking import chunk_documents
from vector_store import connect_db, create_collection, insert_chunks
from embeddings import generate_embeddings


paths = [
    "knowledge_base/account_management.txt",
    "knowledge_base/company.txt",
    "knowledge_base/faq.txt",
    "knowledge_base/pricing.txt",
    "knowledge_base/refund_policy.txt",
    "knowledge_base/security.txt",
    "knowledge_base/subscriptions.txt",
    "knowledge_base/technical_support.txt"
]


documents = load_documents(paths)
cleaned_documents = clean_documents(documents)
chunks = chunk_documents(cleaned_documents)
client = connect_db()

texts = [chunk["text"] for chunk in chunks]
embeddings = generate_embeddings(texts)

try:
    collection = create_collection(client)
    insert_chunks(collection, chunks, embeddings)
    print(collection.aggregate.over_all(total_count=True).total_count)
finally:
    client.close()
