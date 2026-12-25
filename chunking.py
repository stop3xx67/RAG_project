from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_text(
        text: str,
        chunk_size: int = 400,
        overlap: int = 100,
    ) -> list[str]:


    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        )

    return splitter.split_text(text)


def chunk_documents(
        documents: dict[str, str]
        ) -> list[dict]:

    chunks_list = list()

    for document_id, (path, text) in enumerate(documents.items()):

        chunks = split_text(text)

        for index, chunk in enumerate(chunks):
            chunks_list.append({
                'document_id': document_id,
                'source_name': path.split('/')[-1],
                'chunk_id': index,
                'text': chunk
                })

    return chunks_list

