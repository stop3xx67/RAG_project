def clean_text(text: str) -> str:
    text = text.replace('\t', ' ')

    while '  ' in text:
        text = text.replace('  ', ' ')

    rows = text.split('\n')
    cleaned_rows = list()

    for row in rows:
        if not row.strip():
            continue

        row = row.strip()
        cleaned_rows.append(row)

    text = '\n'.join(cleaned_rows)
    return text


def clean_documents(documents: dict[str, str]) -> dict[str, str]:
    for path, text in documents.items():
        documents[path] = clean_text(text)

    return documents