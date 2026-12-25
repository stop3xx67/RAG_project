from loader import load_documents
from preprocessing import clean_documents
from chunking import chunk_documents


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
cleaned_docs = clean_documents(documents)
chunks = chunk_documents(cleaned_docs)

print(f"Total documents: {len(cleaned_docs)}")
print(f"Total chunks: {len(chunks)}")

for chunk in chunks[:5]:
    print(chunk)
    print(f"Chunk length: {len(chunk['text'])}")
    print("-" * 50)

print(f"Max chunk length: {max(len(c['text']) for c in chunks)}")