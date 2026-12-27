def build_context(chunks) -> str:
    context = list()

    for obj in chunks:
        context.append(f"""
            'Source': {obj.properties['source_name']}
            'Chunk ID': {obj.properties['chunk_id']}
            'Text': {obj.properties['text']}
            """
        )

    return '\n\n'.join(context)
