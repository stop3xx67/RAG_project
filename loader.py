def load_document(path: str) -> str:
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()


def load_documents(paths: list[str]) -> dict[str, str]:
    documents = dict()

    for path in paths:
        documents[path] = load_document(path)

    return documents