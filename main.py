from loader import load_documents
from preprocessing import clean_documents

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

print(len(cleaned_docs))

for path, text in cleaned_docs.items():
    print(f'{path.split('/')[-1]}:', len(text))