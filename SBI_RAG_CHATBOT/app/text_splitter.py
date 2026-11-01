from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter
)

def split_documents(documents):

    header_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=[
            ("#", "heading_1"),
            ("##", "heading_2"),
            ("###", "heading_3")
        ]
    )

    final_chunks = []

    recursive_splitter = RecursiveCharacterTextSplitter(
        chunk_size=3000,
        chunk_overlap=400,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    for document in documents:

        header_chunks = header_splitter.split_text(
            document.page_content
        )

        for chunk in header_chunks:

            metadata = {
                **document.metadata,
                **chunk.metadata
            }

            smaller_chunks = recursive_splitter.split_documents(
                [chunk]
            )

            for small_chunk in smaller_chunks:
                small_chunk.metadata.update(metadata)
                final_chunks.append(small_chunk)

    return final_chunks

