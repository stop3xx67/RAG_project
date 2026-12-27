from rag_pipeline import rag_pipeline
from llm_client import get_response_without_rag


queries = [
    "How much does the Professional plan cost?",
    "How can I reset my CloudDesk password?",
    "What is the refund policy for CloudDesk?",
    "How does CloudDesk protect customer data?",
    "What discounts does CloudDesk offer?",
    "Does CloudDesk support cryptocurrency payments?"
]


for query in queries:
    response_notrag = get_response_without_rag(query)
    response_rag = rag_pipeline(query)

    print(response_notrag)
    print("--------------------------------------------------")
    print(response_rag)


